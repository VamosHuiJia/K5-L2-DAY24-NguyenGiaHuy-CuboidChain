"""Flag cuboids for review using a local VF point cloud and a snapshot CSV.

Nhóm N15 · 7 luật kiểm tự động:
  - R_DAY     (E2): đáy hộp lệch mặt đất > 0,30 m (starter)
  - R_SIZE    (E3): kích thước (l, w, h) ngoài khoảng chuẩn ±15% (starter)
  - R_PTS     (E6): ít hơn 5 điểm LiDAR trong hộp (starter)
  - R_RANGE   (E6): tâm hộp vượt phạm vi ngang 50 m (R-K5-01)
  - R_GHOST   (E6): hộp chưa bật occluded, < 30 điểm và ≥ 80% điểm nằm sát mặt đất (Minh)
  - R_OVERLAP (E6): hai hộp giao trục Z với BEV-IoU ≥ 0,30 (Khanh)
  - R_YAW     (E1): trục chính PCA cụm điểm lệch yaw > 30° mod 180° trên xe thuôn rõ (Khai)
"""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}

GHOST_MAX_POINTS = 30
GHOST_GROUND_BAND = 0.25
GHOST_GROUND_SHARE = 0.8

OVERLAP_IOU_THR = 0.30
OVERLAP_SEARCH_RADIUS = 12.0

YAW_CLASSES = {"Car", "Truck", "Bus"}
YAW_MIN_POINTS = 25
YAW_MIN_ASPECT = 1.4
YAW_MIN_EIG_RATIO = 3.0
YAW_MIN_SPAN_RATIO = 0.35
YAW_MAX_DIFF_DEG = 30.0


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


def rule_range(box, ctx):
    """R-K5-01: flag cuboids whose horizontal center lies outside the 50 m scope."""
    return ["E6"] if math.hypot(box["x"], box["y"]) > 50 else []


def rule_ghost(box, ctx):
    if box.get("occluded"):
        return []
    pts = ctx.points_in_box(box)
    if len(pts) >= GHOST_MAX_POINTS:
        return []
    if len(pts) == 0:
        return ["E6"]
    ground = ctx.ground_z(box)
    if ground is None:
        ground = box["z"] - box["h"] / 2
    share = float(np.mean(pts[:, 2] <= ground + GHOST_GROUND_BAND))
    return ["E6"] if share >= GHOST_GROUND_SHARE else []


def _bev_corners(box):
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    hl, hw = box["l"] / 2, box["w"] / 2
    return [
        (box["x"] + c * u - s * v, box["y"] + s * u + c * v)
        for u, v in ((hl, hw), (-hl, hw), (-hl, -hw), (hl, -hw))
    ]


def _poly_area(poly):
    if len(poly) < 3:
        return 0.0
    return abs(sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _line_cross(p, q, a, b):
    dx, dy, ex, ey = q[0] - p[0], q[1] - p[1], b[0] - a[0], b[1] - a[1]
    denom = dx * ey - dy * ex
    if abs(denom) < 1e-12:
        return q
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / denom
    return p[0] + t * dx, p[1] + t * dy


def _clip_poly(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        inside = lambda p: (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_line_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_line_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def _bev_iou(a, b):
    inter_poly = _clip_poly(_bev_corners(a), _bev_corners(b))
    inter = _poly_area(inter_poly)
    if inter <= 0.0:
        return 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0.0 else 0.0


def _z_overlap(a, b):
    return abs(a["z"] - b["z"]) < (a["h"] + b["h"]) / 2


def rule_overlap(box, ctx):
    for other in ctx.neighbors(box, OVERLAP_SEARCH_RADIUS):
        if _z_overlap(box, other) and _bev_iou(box, other) >= OVERLAP_IOU_THR:
            return ["E6"]
    return []


def rule_yaw(box, ctx):
    if box.get("cls") not in YAW_CLASSES:
        return []
    if box["l"] < box["w"] * YAW_MIN_ASPECT:
        return []
    pts = ctx.points_in_box(box)
    if len(pts) < YAW_MIN_POINTS:
        return []
    ground = ctx.ground_z(box)
    z_cut = (ground if ground is not None else box["z"] - box["h"] / 2) + 0.20
    obj = pts[pts[:, 2] > z_cut]
    if len(obj) < YAW_MIN_POINTS:
        return []
    xy = obj[:, :2] - obj[:, :2].mean(axis=0)
    cov = np.cov(xy.T)
    vals, vecs = np.linalg.eigh(cov)
    if vals[0] <= 1e-6 or vals[1] / vals[0] < YAW_MIN_EIG_RATIO:
        return []
    principal = vecs[:, 1]
    proj = xy @ principal
    span = float(proj.max() - proj.min())
    if span < box["l"] * YAW_MIN_SPAN_RATIO:
        return []
    axis_angle = math.atan2(principal[1], principal[0])
    diff_rad = abs((box["yaw"] - axis_angle + math.pi / 2) % math.pi - math.pi / 2)
    return ["E1"] if math.degrees(diff_rad) > YAW_MAX_DIFF_DEG else []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
