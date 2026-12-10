# Báo cáo điểm yếu v0 · Nhóm N15

> **Bản nháp cần từng thành viên tự xác nhận.** Bài lab yêu cầu mỗi người tự chọn đúng một điểm yếu và một hành động; các ứng viên, hành động và mục tiêu bên dưới được gợi ý từ số liệu, chưa được ghi nhận là lựa chọn cá nhân.

## Nguồn và cách tính

- Nguồn lỗi: `audit_log_r1.csv`; lịch vai: `schedule.csv`; số hộp mẫu số: các snapshot `r1_L<n>_T.csv`.
- T4–T5 trong `docs/lab-day24.html` yêu cầu bảng lỗi theo tác giả và lỗi còn sót theo K1; mỗi người tự chọn một điểm yếu/hành động có số, cùng chỉ số và mục tiêu vòng 2.
- `ngay-24/lab-24.md`, mục T4–T6, yêu cầu giữ cùng định nghĩa, đơn vị và cơ sở so sánh ở hai vòng. Tác giả và sáu frame mỗi phần việc được giữ ở vòng 2.
- Các bảng đếm được bằng `scripts/audit_report.py` trên `audit_log_r1.csv` và `schedule.csv`. Hàng “còn sót sau K1” là lỗi nguồn T/PL được ghi ở lượt 3, quy về người K1 của phần việc.

## Bảng 1 · Mã lỗi × tác giả

| Tác giả | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Huy | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 4 |
| Khai | 1 | 4 | 2 | 0 | 15 | 6 | 0 | 0 | 28 |
| Khanh | 0 | 4 | 1 | 2 | 0 | 12 | 0 | 9 | 28 |
| Minh | 0 | 1 | 2 | 0 | 1 | 0 | 0 | 1 | 5 |

## Bảng 2 · Lỗi còn sót sau lượt K1 × người kiểm K1

| K1 | E1 | E2 | E3 | E4 | E5 | E6 | E7 | E8 | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Huy | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| Khai | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| Khanh | 1 | 0 | 1 | 0 | 15 | 0 | 0 | 0 | 17 |
| Minh | 5 | 1 | 0 | 3 | 1 | 6 | 0 | 61 | 77 |

Các bảng dùng để mỗi người tự đọc dòng của mình, không phải bảng xếp hạng. Lỗi `E5` là vật thiếu và không có hộp; vì vậy không nhất thiết có cùng đơn vị/mẫu số như lỗi gắn với cuboid.

## Bảng 3 · Ứng viên điểm yếu và hành động để thành viên chọn

Các ứng viên sau đây lấy từ lỗi tác giả ở Bảng 1; người trong nhóm cần xác nhận hoặc thay bằng lựa chọn khác trước khi nộp. Baseline/mục tiêu là đề xuất để giữ cùng phép đo trên phần việc và frame tương ứng ở vòng 2.

| Thành viên | Ứng viên từ audit vòng 1 | Hành động gợi ý (chưa được xác nhận) | Chỉ số và baseline đề xuất | Mục tiêu đề xuất | Trạng thái |
| --- | --- | --- | --- | --- | --- |
| Huy · L1 | E2: 4 lỗi trên 67 cuboid | Trước khi lưu, đối chiếu đáy hộp với mặt đường ở Side view. | E2/10 cuboid; `4/67×10 = 0,60` | `≤ 0,30` E2/10 cuboid | Chờ Huy chọn/xác nhận |
| Khai · L2 | E5: 15 vật thiếu trong 6 frame | Quét từng frame tìm vật đủ điều kiện trong phạm vi 50 m trước khi bàn giao. | E5/frame; `15/6 = 2,50` | `≤ 1,25` E5/frame | Chờ Khai chọn/xác nhận |
| Khanh · L3 | E6: 12 lỗi hộp ma trên 124 cuboid | Xác nhận cụm điểm và đối chiếu mặt đất/camera trước khi giữ hoặc xóa hộp ít điểm. | E6/10 cuboid; `12/124×10 = 0,97` | `≤ 0,48` E6/10 cuboid | Chờ Khanh chọn/xác nhận |
| Minh · L4 | E3: 2 lỗi kích thước trên 42 cuboid | Đối chiếu Top/Side và camera khi chiều hộp sát biên lớp. | E3/10 cuboid; `2/42×10 = 0,48` | `≤ 0,24` E3/10 cuboid | Chờ Minh chọn/xác nhận |

Sau khi xác nhận, cập nhật cột hành động/mục tiêu theo lựa chọn của từng người. Không để trạng thái “chờ” trong bản nộp cuối. Kết quả vòng 2 chỉ điền sau khi đã đo trên audit và snapshot vòng 2.

## Lỗi lặp lại của nhóm và đề xuất

`cr_form.csv` đã có bốn đề xuất `DX-01` đến `DX-04`, đều mang trạng thái `da_duyet`; thay đổi áp dụng được ghi trong changelog của `guideline_v1.md`. T4–T5 yêu cầu ít nhất ba đề xuất và coach duyệt ít nhất một; đối chiếu trạng thái hiện có đáp ứng số lượng đó.
