# Guideline v0 · Day 24 · CuboidChain (Khai)

- **Phiên bản:** v0 (T1) · **Phạm vi:** 5 lớp (`Car`, `Truck`, `Bus`, `Cyclist`, `Pedestrian`), bán kính ngang `√(x² + y²) ≤ 50 m`, chế độ `CUBOID SHAPE` (không dùng Track).
- **Hệ tọa độ VF:** `+x` trái, `+y` sau (`-y` trước, trùng `cam01`), `+z` lên (mặt đường `≈ -1,7 m`), `yaw` tính từ `+x` ngược chiều kim đồng hồ.

## 1. Quy tắc đo được (Rule ID)

| Rule ID | Hạng mục | Tiêu chí đạt chuẩn (đo được) | Mã lỗi nếu vi phạm |
| :--- | :--- | :--- | :--- |
| `R-K5-01` | Phạm vi & đối tượng | Vật hợp lệ trong `≤ 50 m` phải có hộp; không vẽ ngoài `50 m` hoặc hộp không có vật thật (mặt đất, tường, cây). | `E5`, `E6` |
| `R-K5-02` | Che khuất & thưa điểm | Vẽ khi thấy `≥ 15–20%` thể tích hoặc nhận diện rõ trên camera; bật `occluded = 1` nếu bị che một phần. Hộp `< 5` điểm phải đối chiếu camera trước khi giữ. | `E8`, `E6` |
| `R-K5-03` | Hướng đầu (`yaw`) | Vạch đỏ `+X` hướng về đầu xe (hoặc hướng đi/mặt với người). Bắt buộc đối chiếu camera để phân biệt đầu/đuôi; sai số góc `≤ 30°`. | `E1` |
| `R-K5-04` | Đáy `z` & độ thẳng đứng | Đáy `z - h/2` chạm mặt đường quanh hộp (`\|z_đáy - z_đất\| ≤ 0,30 m`). Chỉ xoay ở `Top`, giữ `rx = ry = 0` ở `Side`/`Front`. | `E2` |
| `R-K5-05` | Kích thước & phân lớp (`Car`/`Truck`) | `(l, w, h)` trong khoảng Bảng 4.3, sai số vòng 1 `≤ ±15%`. Phân biệt `Car` vs `Truck` theo kết cấu thùng/chiều dài-cao và camera; không nhầm `Pedestrian` ↔ `Cyclist`. | `E3`, `E4` |
| `R-K5-06` | Tâm hộp (`x, y`) | Bao trọn điểm vật, không bao dư; tâm hộp lệch cụm điểm `≤ 0,30 m` (tương ứng `BEV-IoU ≥ 0,70`). | `E7` |

## 2. Bảng mã lỗi chung (dùng cho `audit_log_r1.csv`)

| Mã | Lỗi | Tiêu chí nhận ra | Mức mặc định |
| :--- | :--- | :--- | :--- |
| `E1` | Sai hướng | Lệch `> 90°` (ngược đầu) = `nang`; lệch `30°–90°` = `chinh` | `nang` / `chinh` |
| `E2` | Sai đáy `z` | Đáy lơ lửng hoặc chìm `> 0,30 m` so với mặt đường | `chinh` |
| `E3` | Sai kích thước | Dài, rộng hoặc cao lệch `> 15%` hoặc ngoài khoảng lớp | `chinh` |
| `E4` | Sai lớp | Nhầm lớp (`Pedestrian` ↔ `Cyclist` là `nang`; `Car`/`Truck`/`Bus` là `chinh`) | `nang` / `chinh` |
| `E5` | Thiếu vật | Vật đủ điều kiện trong `50 m` không có hộp (`≤ 30 m` = `nang`, `>30–50 m` = `chinh`) | `nang` / `chinh` |
| `E6` | Hộp ma | Hộp không có vật thật (ít điểm, trùng đất/tường/cây) | `chinh` |
| `E7` | Lệch tâm | Tâm lệch cụm điểm `> 0,30 m` (so Gold: `BEV-IoU ∈ [0,5; 0,7)`) | `chinh` |
| `E8` | Sai `occluded` | Bật/tắt `occluded` sai so với quy tắc `15–20%` | `nhe` |

## 3. Quy ước ghi nhận & đổi quy tắc

- Mỗi dòng `audit_log` ghi rõ `nguon_loi` (`T` / `K1` / `PL`), `ma_loi`, `muc`, `Rule ID` và bằng chứng quan sát được ở `ghi_chu`.
- Ca mơ hồ: ghi bằng chứng vào `ghi_chu`, chuyển phân xử. Mọi thay đổi sang `guideline_v1.md` phải đi qua `cr_form.csv` và có trạng thái `da_duyet`.
