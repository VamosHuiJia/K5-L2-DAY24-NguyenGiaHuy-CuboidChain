"""QC5 · lấy mẫu cuboid có seed và tính quyết định lô theo mục 8.5 của hướng dẫn lab.

    # T7: lập mẫu từ bộ v1 (r2_L*_K2.csv) và lịch quét frame
    python scripts/qc5_tool.py sample --seed 2415 --hard s02f57,s03f40 --out-dir ket-qua

    # sau khi cả nhóm điền ma_loi/muc/... vào hai CSV
    python scripts/qc5_tool.py decide --hard s02f57,s03f40 --out-dir ket-qua

Quy ước giá trị khi điền:
  qc5.csv        muc: trống (đạt) | nhe | chinh | nang ; ambiguous_pending: no | yes
  qc5-frames.csv trang_thai: chua_quet | khong_phat_hien | xac_minh | cho_phan_xu
                 mỗi frame trong lịch quét giữ một dòng; thêm dòng cho từng phát hiện.
"""

import argparse
import csv
import math
from pathlib import Path
import random
import re
import sys

QC_FIELDS = "qc_id,lat,frame,box_id,class,dist_m,dung_sai,ma_loi,muc,rule_id,ambiguous_pending,ghi_chu".split(",")
FR_FIELDS = ("lat,frame,finding_id,trang_thai,class,dist_m,ma_loi,muc,rule_id,bang_chung,"
             "nguoi_kiem,nguoi_phan_xu,ghi_chu").split(",")
RANGE_M, FAR_M = 50.0, 30.0
MIN_TOTAL, MIN_PER_LAT, MIN_HARD = 60, 10, 6
SEVERITIES = {"", "nhe", "chinh", "nang"}
FRAME_STATES = {"chua_quet", "khong_phat_hien", "xac_minh", "cho_phan_xu"}


def read_v1(snap_dir):
    paths = sorted(snap_dir.glob("r2_L*_K2.csv"))
    if not paths:
        raise ValueError(f"Không thấy r2_L*_K2.csv trong {snap_dir}")
    boxes, frames = [], {}
    for path in paths:
        lat = re.fullmatch(r"r2_(L\d+)_K2", path.stem).group(1)
        with path.open(newline="", encoding="utf-8-sig") as handle:
            for row in csv.DictReader(handle):
                frames.setdefault(lat, {}).setdefault(row["frame"], 0)
                dist = math.hypot(float(row["x"]), float(row["y"]))
                if dist <= RANGE_M:
                    frames[lat][row["frame"]] += 1
                    boxes.append({"lat": lat, "frame": row["frame"], "box_id": row["id"],
                                  "class": row["class"], "dist_m": round(dist, 1)})
    return paths, boxes, frames


def read_schedule(path):
    if not path.exists():
        return {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return {row["lat"]: row["frames"].split() for row in csv.DictReader(handle)}


def pick(pool, chosen, n, rng, cond=lambda b: True):
    cands = [b for b in pool if cond(b) and id(b) not in chosen]
    rng.shuffle(cands)
    for b in cands[:n]:
        chosen[id(b)] = b
    return len(cands[:n])


def cmd_sample(args):
    out = args.out_dir
    paths, boxes, frames = read_v1(out / "snapshots")
    for name in ("qc5.csv", "qc5-frames.csv"):
        if (out / name).exists() and not args.force:
            sys.exit(f"{out / name} đã có. Thêm --force nếu chắc chắn muốn tạo lại.")
    hard = set(filter(None, args.hard.split(","))) if args.hard else set()
    rng = random.Random(args.seed)
    lats = sorted({b["lat"] for b in boxes}, key=lambda s: int(s[1:]))
    chosen = {}
    notes = []
    # Thứ tự: frame khó → Truck/Bus → dải 30–50 m → lấp đủ mỗi phần việc → lấp đủ tổng.
    if hard:
        got = pick(boxes, chosen, args.hard_n, rng, lambda b: b["frame"] in hard)
        if got < MIN_HARD:
            notes.append(f"chỉ có {got} hộp ở frame khó (cần ≥{MIN_HARD}) → báo coach")
    else:
        notes.append("chưa có danh sách frame khó do coach chỉ định → hạn ngạch frame khó chưa xác minh")
    big = [b for b in boxes if b["class"] in ("Truck", "Bus")]
    if big and not any(b["class"] in ("Truck", "Bus") for b in chosen.values()):
        pick(big, chosen, 1, rng)
    for lat in lats:
        part = [b for b in boxes if b["lat"] == lat]
        if not any(b["dist_m"] > FAR_M and b["lat"] == lat for b in chosen.values()):
            pick(part, chosen, 1, rng, lambda b: b["dist_m"] > FAR_M)
        have = sum(b["lat"] == lat for b in chosen.values())
        got = pick(part, chosen, max(0, args.per_lat - have), rng)
        if have + got < MIN_PER_LAT:
            notes.append(f"{lat}: chỉ có {have + got} hộp trong {RANGE_M:.0f} m (cần ≥{MIN_PER_LAT}) → báo coach")
    if len(chosen) < MIN_TOTAL:
        pick(boxes, chosen, MIN_TOTAL - len(chosen), rng)
    sample = sorted(chosen.values(), key=lambda b: (int(b["lat"][1:]), b["frame"], b["box_id"]))
    if len(sample) < MIN_TOTAL:
        notes.append(f"tổng mẫu {len(sample)} < {MIN_TOTAL} → Hold, báo coach (không lặp hộp)")

    with (out / "qc5.csv").open("w", newline="", encoding="utf-8") as handle:
        w = csv.DictWriter(handle, QC_FIELDS)
        w.writeheader()
        for i, b in enumerate(sample, 1):
            w.writerow(dict(b, qc_id=f"Q{i:02d}", dung_sai="", ma_loi="", muc="", rule_id="",
                            ambiguous_pending="no", ghi_chu="frame_kho" if b["frame"] in hard else ""))

    # Lịch quét: mỗi phần việc 1 frame thưa nhất (kể cả frame 0 hộp) + 1 frame ngẫu nhiên khác.
    schedule = read_schedule(out / "schedule_r2.csv")
    plan = []
    for lat in lats:
        counts = {f: frames.get(lat, {}).get(f, 0) for f in schedule.get(lat, frames.get(lat, {}))}
        sparse = min(counts, key=lambda f: (counts[f], f))
        rest = sorted(set(counts) - {sparse})
        extra = [rng.choice(rest)] if rest and args.scan_per_lat > 1 else []
        plan += [(lat, f, counts[f]) for f in [sparse] + extra]
    with (out / "qc5-frames.csv").open("w", newline="", encoding="utf-8") as handle:
        w = csv.DictWriter(handle, FR_FIELDS)
        w.writeheader()
        for lat, f, n in plan:
            w.writerow({"lat": lat, "frame": f, "finding_id": "", "trang_thai": "chua_quet",
                        "ghi_chu": f"{n} hộp trong 50 m"})

    print(f"Bộ v1: {', '.join(p.name for p in paths)}")
    print(f"Seed QC: {args.seed} · mẫu {len(sample)} hộp · "
          + " · ".join(f"{lat}={sum(b['lat'] == lat for b in sample)}" for lat in lats))
    print(f"Frame khó: {sum(b['frame'] in hard for b in sample)} · Truck/Bus: "
          f"{sum(b['class'] in ('Truck', 'Bus') for b in sample)} · >30 m: {sum(b['dist_m'] > FAR_M for b in sample)}")
    print("Lịch quét: " + ", ".join(f"{lat}:{f}" for lat, f, _ in plan))
    for n in notes:
        print("! " + n)
    print("Ghi seed QC và mục đích vào session.md.")


def read_rows(path, fields):
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != fields:
            raise ValueError(f"{path.name}: sai cột so với mẫu")
        return list(reader)


def cmd_decide(args):
    out = args.out_dir
    qc = read_rows(out / "qc5.csv", QC_FIELDS)
    fr = read_rows(out / "qc5-frames.csv", FR_FIELDS)
    _, boxes, _ = read_v1(out / "snapshots")
    v1 = {(b["lat"], b["frame"], b["box_id"]): b for b in boxes}
    hard = set(filter(None, args.hard.split(","))) if args.hard else set()
    problems = []

    keys = [(r["lat"], r["frame"], r["box_id"]) for r in qc]
    if len(set(keys)) != len(keys):
        problems.append("qc5.csv có hộp lặp")
    for r in qc:
        k = (r["lat"], r["frame"], r["box_id"])
        if k not in v1:
            problems.append(f"{r['qc_id']}: hộp không có trong bộ v1 trong 50 m")
        if r["muc"] not in SEVERITIES:
            problems.append(f"{r['qc_id']}: muc '{r['muc']}' không hợp lệ")
        if r["muc"] and not r["ma_loi"]:
            problems.append(f"{r['qc_id']}: có mức lỗi nhưng thiếu ma_loi")
        if r["ambiguous_pending"] not in ("yes", "no"):
            problems.append(f"{r['qc_id']}: ambiguous_pending phải là yes/no")
    for r in fr:
        if r["trang_thai"] not in FRAME_STATES:
            problems.append(f"qc5-frames {r['frame']}: trang_thai '{r['trang_thai']}' không hợp lệ")
        if r["trang_thai"] == "xac_minh" and not (r["ma_loi"] and r["muc"] and r["bang_chung"]):
            problems.append(f"qc5-frames {r['frame']}: phát hiện xác minh thiếu ma_loi/muc/bang_chung")

    n = len(set(keys))
    per_lat = {}
    for r in qc:
        per_lat[r["lat"]] = per_lat.get(r["lat"], 0) + 1
    all_lats = sorted({b["lat"] for b in boxes})
    n_hard = sum(r["frame"] in hard for r in qc)
    has_big = any(b["class"] in ("Truck", "Bus") for b in boxes)
    quota_short = []
    if n < MIN_TOTAL:
        quota_short.append(f"tổng {n}/{MIN_TOTAL}")
    quota_short += [f"{lat} {per_lat.get(lat, 0)}/{MIN_PER_LAT}" for lat in all_lats
                    if per_lat.get(lat, 0) < MIN_PER_LAT]
    if not hard:
        quota_short.append("chưa có danh sách frame khó")
    elif n_hard < MIN_HARD:
        quota_short.append(f"frame khó {n_hard}/{MIN_HARD}")
    if has_big and not any(r["class"] in ("Truck", "Bus") for r in qc):
        quota_short.append("thiếu Truck/Bus")

    nang = [r["qc_id"] for r in qc if r["muc"] == "nang"]
    chinh = sum(r["muc"] == "chinh" for r in qc)
    pend_box = sum(r["ambiguous_pending"] == "yes" for r in qc)
    e5_heavy = [r["frame"] for r in fr if r["trang_thai"] == "xac_minh" and r["ma_loi"] == "E5" and r["muc"] == "nang"]
    pend_fr = sum(r["trang_thai"] == "cho_phan_xu" for r in fr)
    unscanned = sorted({r["frame"] for r in fr if r["trang_thai"] == "chua_quet"})
    scanned = sorted({r["frame"] for r in fr if r["trang_thai"] != "chua_quet"})
    scanned_lats = {r["lat"] for r in fr if r["trang_thai"] != "chua_quet"}
    e5_frames = sorted({r["frame"] for r in fr if r["trang_thai"] == "xac_minh" and r["ma_loi"] == "E5"})
    rate = chinh / n if n else None

    if nang or e5_heavy:
        decision, why = "Rework", f"lỗi nặng trong mẫu {nang} hoặc E5 nặng đã xác minh ở {e5_heavy}"
    elif problems:
        decision, why = "Hold", "phiếu mâu thuẫn hoặc thiếu thông tin bắt buộc"
    elif quota_short:
        decision, why = "Hold", "thiếu hạn ngạch: " + ", ".join(quota_short)
    elif rate is not None and rate > 0.05:
        decision, why = "Rework", f"lỗi chính {chinh}/{n} = {rate:.1%} > 5%"
    elif unscanned or set(all_lats) - scanned_lats or pend_box or pend_fr:
        decision, why = "Hold", (f"chưa quét {unscanned or sorted(set(all_lats) - scanned_lats)}"
                                 f" · chờ phân xử {pend_box} hộp, {pend_fr} frame")
    else:
        decision, why = "Release", f"không lỗi nặng, lỗi chính {chinh}/{n} ≤ 5%, quét đủ, không ca chờ"

    print(f"Mẫu: {n} hộp · " + " · ".join(f"{k}={v}" for k, v in sorted(per_lat.items())))
    print(f"Frame khó: {n_hard} · lỗi nặng: {len(nang)} · lỗi chính: {chinh}"
          + (f" ({rate:.1%})" if rate is not None else ""))
    print(f"Quét frame: {len(scanned)} đã quét · E5 xác minh ở {len(e5_frames)}/{len(scanned)} frame"
          f" · E5 nặng: {len(e5_heavy)}")
    for p in problems:
        print("! " + p)
    print(f"QUYẾT ĐỊNH: {decision} · {why}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("sample", help="lập mẫu qc5.csv và lịch quét qc5-frames.csv")
    s.add_argument("--seed", type=int, required=True)
    s.add_argument("--hard", default="", help="frame khó coach chỉ định, cách nhau dấu phẩy")
    s.add_argument("--hard-n", type=int, default=MIN_HARD)
    s.add_argument("--per-lat", type=int, default=15)
    s.add_argument("--scan-per-lat", type=int, default=2)
    s.add_argument("--out-dir", type=Path, default=Path("ket-qua"))
    s.add_argument("--force", action="store_true")
    d = sub.add_parser("decide", help="tính quyết định từ hai CSV đã điền")
    d.add_argument("--hard", default="")
    d.add_argument("--out-dir", type=Path, default=Path("ket-qua"))
    args = parser.parse_args()
    try:
        (cmd_sample if args.cmd == "sample" else cmd_decide)(args)
    except (OSError, ValueError, KeyError) as exc:
        parser.exit(2, f"{exc}\n")


if __name__ == "__main__":
    main()
