"""Đề xuất luật E1 "lệch trục so với cụm điểm" (Khai) để ghép vào ket-qua/checks.py.

Kiểm tra góc lệch giữa hướng hộp (yaw) và trục chính (PCA) của cụm điểm LiDAR
bên trong hộp đối với xe có dáng thuôn (Car, Truck, Bus).

Giới hạn quan trọng (theo TEAM.md & guideline_v0):
- Trục chính PCA chỉ đo góc lệch modulo 180°, KHÔNG dùng để khẳng định đầu hay đuôi xe;
  mọi ca bị gắn cờ phải đối chiếu ảnh camera trước khi kết luận E1.
- Chỉ xét cụm điểm đủ dày (≥ 25 điểm trên mặt đất), thuôn rõ (λ1/λ2 ≥ 4.0) và trải dài
  ≥ 45% chiều dài hộp để tránh báo nhầm ở xe chỉ nhìn thấy mặt đuôi/cản sau (như s04f01 #18340).

Cách ghép: chép hằng số và hàm rule_yaw vào ket-qua/checks.py (cùng cấp với
rule_day/rule_size/rule_pts). checks.py tự nhận mọi hàm tên rule_* và đặt nhãn R_YAW.
"""

import math
import numpy as np

YAW_CLASSES = {"Car", "Truck", "Bus"}
YAW_MIN_POINTS = 25          # số điểm vật thể tối thiểu trên mặt đất
YAW_MIN_ASPECT = 1.4         # tỷ lệ l/w tối thiểu của hộp
YAW_MIN_EIG_RATIO = 3.0      # tỷ lệ trị riêng λ1/λ2 để cụm điểm có trục rõ
YAW_MIN_SPAN_RATIO = 0.35    # độ trải dọc trục chính phải ≥ 35% chiều dài l (tránh chỉ thấy cản sau)
YAW_MAX_DIFF_DEG = 30.0      # ngưỡng lệch trục theo R-K5-03 (≤ 30°)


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
