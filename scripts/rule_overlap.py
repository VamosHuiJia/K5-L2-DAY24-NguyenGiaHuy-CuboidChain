"""Đề xuất luật E6 "hộp trùng / chồng lấn theo BEV-IoU" (Khanh) để ghép vào ket-qua/checks.py.

Phân biệt hộp trùng/chồng lấn với hai vật thật đứng sát nhau:
- Hai vật thật đỗ hoặc đi sát nhau (ví dụ hai xe cách 0,2 m hoặc Cyclist đi cạnh Car)
  có thể chạm nhẹ ở góc BEV nhưng BEV-IoU thực tế ≈ 0 (rất hiếm vượt 0,05–0,10).
- Ngược lại, hai hộp trùng cùng một vật (ví dụ giữ lại hộp pre-label cũ sau khi vẽ hộp mới,
  hoặc hai hộp lồng vào nhau trên cùng thân xe) có BEV-IoU lớn (>= 0,25) và giao nhau theo trục Z.
- Ngưỡng OVERLAP_IOU_THR = 0.25 đủ chặt để bắt hộp trùng/chồng lấn mà không báo nhầm
  khi hai vật thật đứng sát nhau. Khi có cờ, cần mở camera/BEV kiểm tra xem có phải hai vật
  đứng sát hoặc xe kéo rơ-moóc trước khi xóa.

Cách ghép: chép hằng số, các hàm hỗ trợ và hàm rule_overlap vào ket-qua/checks.py (cùng cấp
với rule_day/rule_size/rule_pts). checks.py tự nhận mọi hàm tên rule_* và đặt nhãn R_OVERLAP.
"""

import math

OVERLAP_IOU_THR = 0.25      # BEV-IoU >= 0.25 và giao theo trục Z mới gắn cờ chồng lấn
OVERLAP_SEARCH_RADIUS = 12.0  # m: bán kính tìm hộp lân cận (đủ bao Bus/Truck dài)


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


if __name__ == "__main__":
    # Ca tự tạo (tách khỏi số đo thật) minh họa:
    # 1) Hai hộp trùng nhau trên cùng một xe -> BEV-IoU ~ 0.67 -> gắn cờ ["E6"]
    # 2) Hai xe thật đỗ sát nhau cách 0.20 m -> BEV-IoU = 0.00 -> không gắn cờ []
    class _MockCtx:
        def __init__(self, boxes):
            self.boxes = boxes

        def neighbors(self, box, radius):
            return [
                o for o in self.boxes
                if o["id"] != box["id"]
                and math.hypot(o["x"] - box["x"], o["y"] - box["y"]) <= radius
            ]

    dup_a = {"id": "syn1", "x": 10.0, "y": 5.0, "z": -1.0, "l": 4.4, "w": 1.8, "h": 1.5, "yaw": 0.0}
    dup_b = {"id": "syn2", "x": 10.4, "y": 5.2, "z": -1.0, "l": 4.4, "w": 1.8, "h": 1.5, "yaw": 0.0}
    adj_c = {"id": "syn3", "x": 10.0, "y": 7.0, "z": -1.0, "l": 4.4, "w": 1.8, "h": 1.5, "yaw": 0.0}
    ctx = _MockCtx([dup_a, dup_b, adj_c])

    assert rule_overlap(dup_a, ctx) == ["E6"], "Phải gắn cờ cặp hộp chồng lấn"
    assert rule_overlap(adj_c, ctx) == [], "Không được gắn cờ hai xe thật đứng sát 0.20 m"
    print(f"Self-test OK: dup BEV-IoU={_bev_iou(dup_a, dup_b):.3f}, adj BEV-IoU={_bev_iou(dup_a, adj_c):.3f}")
