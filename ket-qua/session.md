# Phiên Day 24 · N15

- Ngày thiết lập: 2026-12-10 (giờ Việt Nam).
- Mã nhóm: `N15`; SEED chọn frame: `15`, từ MSSV lead `2A202603215`.
- Nguồn: lead yêu cầu nhóm tự chọn mã nhóm, SEED và frame trong chat; không phải gói frame coach đã cấp.
- Thành viên theo thứ tự cố định: Huy, Khai, Khanh, Minh. Vai phụ trách xem `TEAM.md`.
- Dữ liệu: `Data-VF/` tại gốc repo; 5 sequence ×60 BIN. Không đưa dữ liệu thô vào hồ sơ Public.
- Cách chọn: tạo population gồm `s01f00`…`s01f59`, rồi sequence 02…05; dùng `random.Random(15).sample(population, 24)`; giữ nguyên thứ tự, chia 6 mã liên tiếp/phần.
- Mỗi chỉ số frame là vị trí từ 0 trong danh sách BIN xếp theo tên tăng dần, khớp cách đọc của `scripts/checks_starter.py`.
- SHA256: `32c6b632eeed4e16ba250c8f400a86093334c2e6d532ff4e0a7923d9597d6fb2`, tính trên 24 dòng UTF-8/LF, có LF cuối.
- SEED lấy mẫu QC: chưa chốt, ghi riêng khi tới T7.

## Căn cứ yêu cầu

- `../docs/lab-day24.html`, mục 3 và mục 7: 6 frame/người, lịch T/K1/K2, mã nhóm/SEED/SHA256 trong phiên.
- `../ngay-24/lab-24.md`, mục T1–T3: dùng `scripts/session.py` tạo lịch; vòng 2 giữ T/frame, đổi K1/K2.
- `../SUBMISSION.md`, phần Bài thực hành CVAT theo nhóm: nộp `session.md`, `schedule.csv`, `schedule_r2.csv`.

## Vòng 1

| Phần | Frame | T | K1 | K2 | Task ID |
| --- | --- | --- | --- | --- | --- |
| L1 | s02f46 s01f05 s05f26 s01f18 s02f20 s03f02 | Huy | Khai | Khanh | 84 |
| L2 | s01f08 s01f28 s02f15 s04f08 s01f59 s03f53 | Khai | Khanh | Minh | 47 |
| L3 | s04f58 s04f02 s03f23 s04f20 s03f14 s03f56 | Khanh | Minh | Huy | 44 |
| L4 | s02f57 s02f45 s04f01 s03f40 s02f54 s03f36 | Minh | Huy | Khai | 45 (máy Minh, CVAT 2.83.0) |

## Vòng 2

| Phần | Frame | T | K1 | K2 |
| --- | --- | --- | --- | --- |
| L1 | s02f46 s01f05 s05f26 s01f18 s02f20 s03f02 | Huy | Khanh | Khai |
| L2 | s01f08 s01f28 s02f15 s04f08 s01f59 s03f53 | Khai | Minh | Khanh |
| L3 | s04f58 s04f02 s03f23 s04f20 s03f14 s03f56 | Khanh | Huy | Minh |
| L4 | s02f57 s02f45 s04f01 s03f40 s02f54 s03f36 | Minh | Khai | Huy |

## Trạng thái và việc còn chờ

- Đã chọn frame và tạo hai lịch; cả 4 phần việc đã tạo task (L1 84, L2 47, L3 44, L4 45) và nạp pre-label.
- Chưa chỉ định frame khó. Đã có snapshot gốc `snapshots/r0_L1.csv`; chưa có snapshot sau lượt T/K1/K2 hay kết quả QC/Gold.
- Task ở máy tác giả; K1/K2 sang máy đó để kiểm theo quy định lab.
- L4 (2026-12-10): task 45 `D14-DAY24-N15-L4-A`, 6 frame; pre-label PointPillars với `best_config.json` Day 14 của Minh (score_thr 0,3, range 50 m) → 158 hộp (Car 101, Cyclist 47, Pedestrian 10); `snapshots/r0_L4.csv` xuất trước khi sửa. Cấu hình mặc định cho 243 hộp; chờ nhóm xác nhận cấu hình chung ở T2.
- L4 lượt T: `snapshots/r1_L4_T.csv` = 42 hộp (giữ 22, sửa 14, xóa 122, thêm 6; chi phí sửa 49,6 so với vẽ từ đầu 42). Trong lượt T, 8 hộp Car bị `R_DAY` gắn cờ E2 (lơ lửng +0,31…+0,74 m) được hạ đáy về mặt đất ước tính của `checks_starter.ground_z` bằng script, và 1 hộp nghiêng được đưa về rx = ry = 0 (R-K5-04); xóa 1 hộp trùng xe ghi dữ liệu (cách LiDAR 0,4 m). Còn 1 cờ E3 (`18361`, Cyclist dài 1,24 m) để K1 xem camera.
- L3 lượt K1 (Minh, 2026-12-10): Khánh không mở CVAT task 44 cho K1, nên K1 sửa trực tiếp trên snapshot: `snapshots/r1_L3_T.csv` (124 hộp) → `snapshots/r1_L3_K1.csv` (115 hộp). Đã hạ/nâng đáy 20 hộp E2 về mặt đất ước tính của `checks_starter.ground_z` và xóa 9 hộp E6 ngoài 50 m. Chưa sửa 7 dòng: 7165, 7294, 7295 (mặt đất ước tính bất thường, nghi cờ nhầm), E3 7163 và E4 7130, 7139, 7239 (cần camera). `checks_starter` trên `r1_L3_K1.csv` còn đúng 4 cờ đó. Task 44 trong CVAT vẫn là bản lượt T; nếu K2 cần sửa trong CVAT thì phải nạp lại theo `r1_L3_K1.csv`.

## Chuẩn bị L1 của Huy

- CVAT: 2.84.0; SDK: 2.84.0. `pp_selftest.py --data <Data-VF>` trong môi trường Day 14 đã báo `TẤT CẢ OK`.
- [Task 84](http://localhost:8080/tasks/84), [job 159](http://localhost:8080/tasks/84/jobs/159), tên `D14-DAY24-N15-L1-A` theo quy ước đặt tên của công cụ Day 14. Đây là phần việc Day 24/L1, không phải tập frame Day 14 cũ.
- Dùng `scripts/vf_cvat.py prelabel` của repo Day 14 với `--student DAY24-N15-L1 --task A --frames <local/frames_L1.txt>` để tạo task trống; không dùng `--replace`.
- Chạy `scripts/pp_prelabel.py` của Day 14 trên đúng danh sách L1, dùng cấu hình sẵn có của Huy tại `d14_215/best_config.json`: `score_thr=0.5`, `passes=4`, `range_m=50`. Chưa có cấu hình của thành viên khác để so sánh chi phí sửa; không khẳng định đây là cấu hình tốt nhất của cả nhóm.
- Kết quả model lưu local ở `local/pp_L1.json`, chuyển bằng `scripts/prelabel.py to-csv` thành `local/pre_L1.csv`, rồi `push` vào task trống: 90 cuboid, 0 hộp bị bỏ qua.
- Snapshot `snapshots/r0_L1.csv`: 90 cuboid có ID thật từ CVAT, xuất ngay sau nạp, trước lượt tác giả. Phân lớp: Car 75, Cyclist 13, Pedestrian 2; task vẫn có đủ 5 lớp theo đề.
- Đã gọi API đọc related images của cả 6 frame: mỗi frame trả về ZIP có 7 ảnh camera, tổng 42 ảnh. Không đưa các ảnh này vào hồ sơ Public.
- CVAT sắp frame theo tên tăng dần; danh sách gán việc vẫn giữ nguyên, các công cụ nối bằng mã frame.

| Thứ tự trong CVAT (từ 0) | Frame | Cuboid r0 | Ảnh camera |
| --- | --- | --- | --- |
| 0 | s01f05 | 16 | 7 |
| 1 | s01f18 | 15 | 7 |
| 2 | s02f20 | 14 | 7 |
| 3 | s02f46 | 10 | 7 |
| 4 | s03f02 | 15 | 7 |
| 5 | s05f26 | 20 | 7 |

Căn cứ chuẩn bị: `../README.md`, mục Chuẩn bị nếu làm thực hành CVAT; `../ngay-24/lab-24.md`, các mục Tạo task CVAT 3D và Nạp pre-label và xuất snapshot. Trước khi sửa theo lượt T, nhóm cần chốt guideline v0 theo T1 trong `../docs/lab-day24.html`; không coi pre-label là nhãn đã nghiệm thu.
