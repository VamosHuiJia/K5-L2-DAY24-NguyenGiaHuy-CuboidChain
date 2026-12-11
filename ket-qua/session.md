# Phiên Day 24 · N15

- Ngày thiết lập: 2026-12-10 (giờ Việt Nam).
- Mã nhóm: `N15`; SEED chọn frame: `15`, từ MSSV lead `2A202603215`.
- Nguồn: lead yêu cầu nhóm tự chọn mã nhóm, SEED và frame trong chat; không phải gói frame coach đã cấp.
- Thành viên theo thứ tự cố định: Huy, Khai, Khanh, Minh. Vai phụ trách xem `TEAM.md`.
- Dữ liệu: `Data-VF/` tại gốc repo; 5 sequence ×60 BIN. Không đưa dữ liệu thô vào hồ sơ Public.
- Cách chọn: tạo population gồm `s01f00`…`s01f59`, rồi sequence 02…05; dùng `random.Random(15).sample(population, 24)`; giữ nguyên thứ tự, chia 6 mã liên tiếp/phần.
- Mỗi chỉ số frame là vị trí từ 0 trong danh sách BIN xếp theo tên tăng dần, khớp cách đọc của `scripts/checks_starter.py`.
- SHA256: `32c6b632eeed4e16ba250c8f400a86093334c2e6d532ff4e0a7923d9597d6fb2`, tính trên 24 dòng UTF-8/LF, có LF cuối.
- SEED lấy mẫu QC: `2415` (2415 = SEED nhóm 15 + hai số cuối MSSV lead 15), dùng khi tạo mẫu từ snapshot K2 hiện có.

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
- Vòng 1 hiện có 16 snapshot: bốn `r0_L<n>.csv` và đủ 12 snapshot `r1_T/K1/K2`; `audit_log_r1.csv`, `audit_report_r1.json` và báo cáo đo script đã có. Checkpoint `round-1` đạt cấu trúc.
- Vòng 2 hiện đủ 12/12 snapshot T/K1/K2. `r2_L3_T.csv`, `r2_L3_K1.csv`, `r2_L3_K2.csv` có 110 hộp; `r2_L4_T.csv`, `r2_L4_K1.csv`, `r2_L4_K2.csv` có 43 hộp. `r2_L3_K1.csv` được tạo từ T với bốn sửa E2 đáy (s04f02 IDs 7227, 7231; s04f20 IDs 7252, 7255). `r2_L3_K2.csv` khác K1 ở bốn hộp này: Minh kiểm K2 trên máy Khánh và trả đáy về bản T. `r2_L4_K2.csv` trùng nội dung K1. Tệp L4 là tệp đã chuẩn bị, chưa phải bằng chứng độc lập rằng thành viên đã thực hiện đủ lượt chuyền.
- `audit_log_r2.csv` có 15 dòng, đủ các cột theo mẫu và có bằng chứng; bốn dòng L3 lượt K2 (Minh, `nguon_loi=K1`) trái với bốn dòng L3 lượt K1, chờ Huy xác nhận; bốn dòng L3 lượt K1 ghi `co_bi_script_co=1`, có chú thích Huy rà soát với AI hỗ trợ theo coach cho phép. Các dòng cũ giữ giá trị đã có. Căn cứ mẫu nhật ký và cổng trước khi chuyền: `../docs/lab-day24.html`, T6 và mục 8.2; `../ngay-24/lab-24.md`, mục T4–T6.
- Đã đo hậu kiểm vòng 2 trên 8 snapshot T/K1 (không đo K2; đo khi audit có 11 dòng, chưa đo lại): 16 cờ, 4 khớp audit, recall `4/11=0,364`, precision tối thiểu `4/16=0,25`. Còn 12 cờ chưa khớp; riêng `s03f23` ID 7165 (`R_YAW/E1`) ở L3 đã xem nhưng giữ nguyên vì cụm điểm thưa/che khuất chưa đủ kết luận hướng; các cờ chưa khớp còn lại cần người kiểm phân loại. Đo hậu kiểm không chứng minh cổng đã chạy trước mọi lần chuyền.
- Đã rút mẫu QC từ các tệp `r2_L<n>_K2.csv` hiện có với seed `2415`: 60 hộp, 15 mỗi phần, có 4 Truck/Bus và 18 hộp trong dải trên 30 đến 50 m. Đã rà 60 ứng viên theo BEV/Side và đối chiếu camera khi cần; 57 hộp ghi `dat`, 3 hộp thưa điểm còn `chua_phan_xu` (Q08, Q22, Q26), chưa tính là lỗi đã xác minh. Minh là QA lead được phân công; nhóm xác nhận thực hiện QC theo phân công này.
- Đã quét 8 frame đã chọn (2/phần) trên 7 camera cùng overlay: 6 frame không có E5 rõ; 2 frame có ứng viên E5 chờ đối chiếu CVAT/phạm vi (L2 `s01f28`, L2 `s03f53`). Không ghi ứng viên thành lỗi đã xác minh. Chưa nhận danh sách frame khó do coach chỉ định, nên chưa đủ hạn ngạch ≥6 cuboid ở frame khó. `decision.md` ghi **Hold**, chưa ký nghiệm thu. Căn cứ: `../docs/lab-day24.html`, T7 và mục 8.5; `../ngay-24/lab-24.md`, T7–T9; `../SUBMISSION.md`, mốc QC 5.
- Chưa có Gold do coach công bố; `gold_report.md` để Pending, không tự điền số. `present.pdf` là bản 5 slide trạng thái Hold/Pending. Snapshot `r2_L4_K2.csv` hiện trùng nội dung K1; cần xác nhận nguồn gốc lượt K2 trước khi khóa v1. `member_report_v1.md` đang là số đo tạm tính.
- Task ở máy tác giả; K1/K2 sang máy đó để kiểm theo quy định lab.
- L4 (2026-12-10): task 45 `D14-DAY24-N15-L4-A`, 6 frame; pre-label PointPillars với `best_config.json` Day 14 của Minh (score_thr 0,3, range 50 m) → 158 hộp (Car 101, Cyclist 47, Pedestrian 10); `snapshots/r0_L4.csv` xuất trước khi sửa. Cấu hình mặc định cho 243 hộp; chờ nhóm xác nhận cấu hình chung ở T2.
- L4 lượt T: `snapshots/r1_L4_T.csv` = 42 hộp (giữ 22, sửa 14, xóa 122, thêm 6; chi phí sửa 49,6 so với vẽ từ đầu 42). Trong lượt T, 8 hộp Car bị `R_DAY` gắn cờ E2 (lơ lửng +0,31…+0,74 m) được hạ đáy về mặt đất ước tính của `checks_starter.ground_z` bằng script, và 1 hộp nghiêng được đưa về rx = ry = 0 (R-K5-04); xóa 1 hộp trùng xe ghi dữ liệu (cách LiDAR 0,4 m). Còn 1 cờ E3 (`18361`, Cyclist dài 1,24 m) để K1 xem camera.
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
