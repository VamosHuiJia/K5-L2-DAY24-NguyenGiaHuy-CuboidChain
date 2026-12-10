"""Đề xuất luật E6 "hộp ma" (Minh) để ghép vào ket-qua/checks.py.

Khác rule_pts (chỉ đếm < 5 điểm): luật này gắn cờ hộp có ÍT điểm VÀ phần lớn
số điểm đó nằm sát mặt đất, tức hộp đang bao một mảng đường chứ không bao vật.
Hộp đánh dấu occluded=1 được bỏ qua vì vật bị che có thể ít điểm mà vẫn thật;
ca che khuất thật vẫn phải kiểm bằng camera trước khi kết luận cờ nhầm.

Cách ghép: chép hằng số và hàm rule_ghost vào ket-qua/checks.py (cùng cấp với
rule_day/rule_size/rule_pts). checks.py tự nhận mọi hàm tên rule_* và đặt nhãn
R_GHOST.
"""

import numpy as np

GHOST_MAX_POINTS = 30      # hộp có từ ngần này điểm trở lên không bị xét
GHOST_GROUND_BAND = 0.25   # m: điểm trong khoảng này trên mặt đất coi là điểm đất
GHOST_GROUND_SHARE = 0.8   # tỷ lệ điểm đất tối thiểu để gắn cờ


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
        # Không ước được mặt đất thì lấy đáy hộp làm mốc.
        ground = box["z"] - box["h"] / 2
    share = float(np.mean(pts[:, 2] <= ground + GHOST_GROUND_BAND))
    return ["E6"] if share >= GHOST_GROUND_SHARE else []
