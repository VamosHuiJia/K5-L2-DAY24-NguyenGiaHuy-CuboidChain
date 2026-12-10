# Nội dung Slide 2 & Slide 3 · Khai (Guideline Owner)

## Slide 2 · Dây chuyền & tiến hóa Guideline (`v0 → v1`)
- **Guideline v0 (T1):** 1 trang, 6 Rule ID đo được (`R-K5-01`..`R-K5-06`), 8 mã lỗi chuẩn `E1`–`E8`, phạm vi `≤ 50 m`, `CUBOID SHAPE` thẳng đứng (`rx = ry = 0`).
- **4 Đề xuất thay đổi (`cr_form.csv`, đã duyệt áp dụng vào `guideline_v1.md`):**
  1. `DX-01` (`R-K5-04`): `E2` chiếm `42/69` dòng audit vòng 1 (`60,9%`), có `1` ca `K1` sửa `E2` làm cắt nóc (`s04f01 #18340`) và `2` cờ nhầm do rào chắn (`s01f59 #7842`, `s03f53 #7876`) $\to$ bắt buộc kiểm đồng thời đáy & nóc ở `Side`/`Front` + ghi chú ngoại lệ rào chắn.
  2. `DX-02` (`R-K5-01`): `E6` chiếm `16/69` dòng (`23,2%`), riêng `L2` có `6/6` hộp vượt `50 m` (`51,47–73,29 m`) $\to$ bắt buộc chạy cổng lọc `≤ 50 m` + `R_PTS`/`R_GHOST`/`R_OVERLAP` trước khi chuyền `K1`.
  3. `DX-03` (`R-K5-05`): `6` lỗi `E3` và `3` lỗi `E4` $\to$ đối chiếu camera + `Side`/`Top` khi kích thước sát biên lớp hoặc `> 25 m`.
  4. `DX-04` (`R-K5-02`): `L1` (`67` hộp) và `L2` (`81` hộp) có `0` hộp bật `occluded=1` $\to$ chuẩn hóa bật `occluded=1` khi bị che `≥ 20%` thể tích hoặc che đáy bánh xe.

## Slide 3 · Điểm yếu → Hành động → Kết quả trước/sau (Khai)
- **Baseline vòng 1 (`L2`):** `12` lỗi tác giả / `87` hộp = **`1,38` lỗi/10 hộp** (`6` `E6 > 50 m`, `4` `E2`, `2` `E3`).
- **Hành động đo được ở vòng 2:** Chạy cổng `ket-qua/checks.py` (`6` luật, gồm `R_YAW` tự viết) + lọc `≤ 50 m` + kiểm đồng thời đáy/nóc ở góc `Side` trước khi chuyền; xóa hộp trùng `s01f28 #K2-L2-03` (`R_OVERLAP`) và bật `occluded=1` cho `2` ca bị rào chắn che đáy (`#7842`, `#7876`).
- **Kết quả vòng 2 (`L2`):** `2` lỗi / `95` hộp = **`0,21` lỗi/10 hộp** (mục tiêu `≤ 0,30`, giảm `84,8%`, đạt **`100%` mục tiêu**).
- **Đóng góp kiểm chéo:** Vòng 1 `K1(L1)` bắt `11` lỗi `E2` (`3 T, 8 PL`) và loại `2` cờ nhầm; `K2(L4)` bắt `3` lỗi (`1` lỗi `K1` gây thêm trên `#18340`). Vòng 2 `K1(L4)` bắt `2` ca cắt nóc (`#18335`, `#18344`); `K2(L1)` bắt `2` ca cắt nóc (`#35881`, `#35873`).
