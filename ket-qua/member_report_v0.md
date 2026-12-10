# Báo cáo điểm yếu vòng 1 · `member_report_v0.md` (T5)

- **Nhóm:** `N15` (Huy, Khai, Khanh, Minh) · **Phụ trách tổng hợp:** Nguyễn Quốc Khánh (`Khanh`, Audit Lead)
- **Nguồn dữ liệu:** `ket-qua/audit_log_r1.csv`, `ket-qua/audit_report_r1.json` và 16 snapshot vòng 1 (`r0`, `r1_T`, `r1_K1`, `r1_K2` cho `L1`–`L4`).

## 1. Tổng hợp lỗi vòng 1 theo `audit_report_r1.json`

### Lỗi tác giả (`loi_tac_gia`)

| Tác giả | Phần việc | Số hộp `r1_T` | Phân bố mã lỗi (`audit_report_r1.json`) | Tổng lỗi tác giả | Tỷ lệ (lỗi / 10 hộp) |
| --- | --- | ---: | --- | ---: | ---: |
| `Huy` | `L1` | 67 | `E2=4` | 4 | **0,60** |
| `Khai` | `L2` | 87 | `E1=1, E2=4, E3=2, E5=15, E6=6` *(trước K2: `12` lỗi = `1,38`)* | 28 | **3,22** *(trước K2: 1,38)* |
| `Khanh` | `L3` | 124 | `E2=4, E3=1, E4=2, E6=12, E8=9` | 28 | **2,26** |
| `Minh` | `L4` | 42 | `E2=1, E3=2, E5=1, E8=1` | 5 | **1,19** |

### Lỗi còn tồn sau lượt K1 (`loi_con_ton_sau_k1`)

- **Huy** (`K1` của `L4`): `E2=1, E3=1` (tổng `2`).
- **Khai** (`K1` của `L1`): `E2=1` (tổng `1`, chưa tính 4 ca `E3` do K1 kéo riêng cạnh đáy ở `L1` được K2 bắt và ghi `nguon_loi=K1`).
- **Khanh** (`K1` của `L2`): `E1=1, E3=1, E5=15` (tổng `17` lỗi sót sau lượt K1, chủ yếu là `E5` ở các frame đông vật và chưa đối chiếu hết camera ở lượt K1).
- **Minh** (`K1` của `L3`): `E1=5, E2=1, E4=3, E5=1, E6=6, E8=61` (tổng `77`, chủ yếu do K1 chưa bật `occluded=1` và chưa rà camera cho `E1`/`E4`/`E6`).

## 2. Điểm yếu, hành động và mục tiêu vòng 2 (cùng đơn vị `lỗi tác giả / 10 hộp`)

| Thành viên | Điểm yếu có số từ vòng 1 | Một hành động đo được trước khi chuyền | Chỉ số / đơn vị / mẫu số | Baseline vòng 1 | Mục tiêu vòng 2 |
| --- | --- | --- | --- | ---: | ---: |
| **Huy** (`L1`) | 4 lỗi đáy `E2` trên 67 hộp `L1` (3 ca từ PL giữ nguyên, 1 ca tự sửa còn lệch `> 0,30 m`) = `0,60 lỗi/10 hộp`. | Đề xuất: chạy `ket-qua/checks.py` kiểm `R_DAY` + rà mép nóc/đáy ở góc `Side` (`DX-01`) cho 100% hộp trước khi xuất `r2_L1_T.csv`. | Số lỗi tác giả / 10 hộp `L1` | `0,60` | **`≤ 0,20`** |
| **Khai** (`L2`) | Vòng 1 ghi nhận 12 lỗi trước K2 (`4 E2, 2 E3, 6 E6 > 50 m`) = `1,38 lỗi/10 hộp` (sau K2 bổ sung thêm `15 E5, 1 E1`). | Chạy cổng `checks.py` + lọc `≤ 50 m` và soi đồng thời đáy & nóc ở góc `Side` + đối chiếu camera (`DX-01`, `DX-02`) trước khi chuyền. | Số lỗi tác giả / 10 hộp `L2` | `1,38` | **`≤ 0,30`** |
| **Khanh** (`L3`) | 28 lỗi tác giả trên 124 hộp `L3` (`E6=12` do giữ hộp `> 50 m`/hộp ma, `E8=9`, `E2=4`, `E4=2`, `E3=1`) = `2,26 lỗi/10 hộp`. | Chạy cổng `checks.py` lọc `≤ 50 m` + rà điểm nóc (`DX-01`) và kiểm tra `occluded=1` theo camera (`DX-04`) cho toàn bộ hộp `L3` trước khi xuất `r2_L3_T.csv`. | Số lỗi tác giả / 10 hộp `L3` | `2,26` | **`≤ 0,40`** |
| **Minh** (`L4`) | 5 lỗi tác giả trên 42 hộp `L4` (`E3=2`, `E2=1`, `E5=1`, `E8=1`) = `1,19 lỗi/10 hộp`; riêng E3 là `2/42×10 = 0,48 E3/10 hộp`. | Đề xuất: chạy `checks.py`, đối chiếu kích thước/nóc ở `Side`/`Top` (`DX-01`, `DX-03`) và quét camera đủ 6 frame tìm vật thiếu `E5` trước khi xuất `r2_L4_T.csv`. | Tổng số lỗi tác giả / 10 hộp `L4` | `1,19` | **`≤ 0,30`** (mục tiêu dùng theo chỉ đạo của lead để hoàn thiện bảng cải thiện) |
