# Guideline v1 · Day 24 · CuboidChain (Nhóm N15 · Khai)

- **Phiên bản:** v1 (áp dụng cho Vòng 2 · T6 và QC 5 · T7) · **Cơ sở:** cập nhật từ `guideline_v0.md` theo các đề xuất `da_duyet` trong `ket-qua/cr_form.csv`.
- **Phạm vi mặc định:** 5 lớp (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`), bán kính ngang `√(x² + y²) ≤ 50 m`, chế độ `CUBOID SHAPE` (thẳng đứng `rx = ry = 0`). *(Nếu Coach kích hoạt Đơn A ở phút 145: siết phạm vi `≤ 30 m` và dung sai kích thước `±5%` cho Car/Truck/Bus, `±10%` cho Pedestrian/Cyclist.)*
- **Hệ tọa độ VF:** `+x` trái, `+y` sau (`-y` trước, trùng `cam01`), `+z` lên (mặt đường `≈ -1,7 m`), `yaw` tính từ `+x` ngược chiều kim đồng hồ.

## 1. Quy tắc đo được (Rule ID · bản v1)

| Rule ID | Hạng mục | Tiêu chí đạt chuẩn (đo được) | Mã lỗi |
| :--- | :--- | :--- | :--- |
| `R-K5-01` | Phạm vi `≤ 50 m` & cổng hộp ma (`DX-02`) | Trước khi chuyền `T → K1 → K2`, bắt buộc chạy cổng `checks.py` (`R_PTS`, `R_GHOST`) và lọc phạm vi `√(x² + y²) ≤ 50 m`; xóa toàn bộ hộp ngoài `50 m` hoặc chỉ chứa điểm đất. Đạt `0` hộp ngoài `50 m`. | `E5`, `E6` |
| `R-K5-02` | Che khuất & thưa điểm (`DX-04`) | Vẽ khi thấy `≥ 15–20%` thể tích hoặc rõ trên camera. Khi vật bị rào chắn, tường hoặc xe khác che `≥ 20%` thể tích (hoặc che toàn bộ đáy bánh xe), bắt buộc bật `occluded = 1` và ghi chú vật che khuất nếu ít điểm. | `E8`, `E6` |
| `R-K5-03` | Hướng đầu (`yaw`) | Vạch đỏ `+X` hướng về đầu xe (hoặc hướng đi/mặt với người), sai số `≤ 30°`. Luật `R_YAW` chỉ gắn cờ lệch trục modulo `180°`; bắt buộc đối chiếu ảnh camera để phân biệt đầu/đuôi. | `E1` |
| `R-K5-04` | Đáy `z` & bảo toàn nóc (`DX-01`) | Đáy `z - h/2` chạm mặt đường quanh hộp (`\|z_đáy - z_đất\| ≤ 0,30 m`), giữ `rx = ry = 0`. Khi hạ/nâng hộp ở `Side`/`Front`, bắt buộc kiểm đồng thời mép nóc (tăng/giảm `h` nếu cần) để đạt `0` ca `E3` cắt nóc. Với xe bị rào chắn che đáy, giữ đáy theo mặt đường thực và ghi chú ngoại lệ thay vì nâng theo rào. | `E2`, `E3` |
| `R-K5-05` | Kích thước & phân lớp (`DX-03`) | `(l, w, h)` trong khoảng Bảng 4.3 (`±15%` mặc định). Khi kích thước sát biên lớp hoặc xe bị cắt mép ở `> 25 m`, bắt buộc đối chiếu camera và `Side`/`Top` để bao trọn thân/nóc xe, đạt `0` ca nhầm `Car`/`Truck`/`Bus` hay `Pedestrian` ↔ `Cyclist`. | `E3`, `E4` |
| `R-K5-06` | Tâm hộp & chống trùng lặp | Tâm `(x, y)` khớp cụm điểm (`≤ 0,30 m`, `BEV-IoU ≥ 0,70`). Kiểm cờ `R_OVERLAP` (BEV-IoU chồng lấn) để xóa hộp trùng hoặc tách hai vật đứng sát. | `E7`, `E6` |

## 2. Quy trình Cổng QC Vòng 2 (T6)

1. Mỗi lượt (`T`, `K1`, `K2`) chạy `python ket-qua/checks.py` trên bản vừa lưu **trước khi chuyền máy**.
2. Mọi cờ phải được xử lý hoặc ghi rõ lý do giữ lại (ví dụ cờ nhầm `R_DAY` do rào chắn che đáy) vào `ket-qua/audit_log_r2.csv` kèm cột `co_bi_script_co`.
3. K2 vòng 2 khóa bộ `r2_L1_K2.csv`…`r2_L4_K2.csv` làm bản `v1` dùng chung cho QC 5 và đối chiếu Gold.

## 3. Changelog `v0 → v1`

| Mã đề xuất | Rule ID | Trạng thái | Người duyệt | Thay đổi đã áp dụng vào `guideline_v1.md` | Căn cứ từ vòng 1 (`audit_log_r1.csv`, 69 dòng) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `DX-01` | `R-K5-04` | `da_duyet` | Huy (Lead) | Bắt buộc kiểm đồng thời mép đáy và mép nóc khi sửa `E2`; thêm ngoại lệ ghi chú rào chắn che đáy. | `E2` chiếm `42/69` dòng (`60,9%`); `1` ca `K1` sửa `E2` làm cắt nóc (`s04f01 #18340`); `2` ca cờ nhầm do rào chắn (`s01f59 #7842`, `s03f53 #7876`). |
| `DX-02` | `R-K5-01` | `da_duyet` | Huy (Lead) | Bắt buộc chạy cổng lọc `≤ 50 m` và `R_PTS`/`R_GHOST` trước khi chuyền `K1`. | `E6` chiếm `16/69` dòng (`23,2%`); riêng `L2` có `6/6` lỗi `E6` do vẽ vượt `50 m` (`51,47–73,29 m`). |
| `DX-03` | `R-K5-05` | `da_duyet` | Huy (Lead) | Bắt buộc đối chiếu camera + `Side`/`Top` cho xe sát biên kích thước hoặc ở `> 25 m`. | `6/69` lỗi `E3` (`L4=3, L2=2, L3=1`) và `3/69` lỗi `E4` (`L3=3`). |
| `DX-04` | `R-K5-02` | `da_duyet` | Huy (Lead) | Làm rõ ngưỡng bật `occluded = 1` khi bị rào/tường/xe che `≥ 20%` thể tích hoặc che đáy bánh xe. | `L1` (`67` hộp) và `L2` (`81` hộp) có `0` hộp bật `occluded=1` ở vòng 1; `L4` có `1` lỗi `E8`. |
