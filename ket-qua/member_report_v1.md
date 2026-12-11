# Báo cáo chỉ số cá nhân vòng 2 · N15

## Căn cứ và cách tính

- `ngay-24/lab-24.md`, mục T4–T6: đo vòng 2 trên snapshot T/K1 theo lịch `schedule_r2.csv`, ghi rõ phần việc và khác biệt về số hộp.
- `RUBRIC.md`, phần **Cách tính 7 điểm cải thiện**: so cùng chỉ số, đơn vị và cơ sở; mức đạt = `(kết quả vòng 2 − baseline vòng 1) / (mục tiêu − baseline vòng 1)`, giới hạn `[0,1]`; thiếu chỉ số/mục tiêu đã chốt thì chưa tính điểm chính thức.
- `docs/lab-day24.html`, mục T6: ghi số cờ còn lại, lỗi tìm được và đo lại chỉ số thành viên.

Kết quả dưới đây tính số lỗi tác giả có trong `ket-qua/audit_log_r2.csv`, chia cho số hộp trong snapshot `r2_L<n>_T.csv`, nhân 10. Số liệu là tạm tính theo audit hiện có; không đại diện cho lỗi không được ghi vào audit.

| Thành viên | Phần | Baseline vòng 1 | Vòng 2 theo audit | Mục tiêu vòng 2 | Mức đạt mục tiêu |
| --- | --- | ---: | ---: | ---: | --- |
| Huy | L1 | E2: `4/67×10 = 0,597` | E2: `0/66×10 = 0,000` | `≤0,20` (mục tiêu dùng theo chỉ đạo của lead) | `100%` |
| Khai | L2 | `12/87×10 = 1,379` | `2/95×10 = 0,211` | `≤0,30` | `100%` theo mục tiêu trong `TEAM.md` |
| Khanh | L3 | `28/124×10 = 2,258` | `4/110×10 = 0,364` | `≤0,40` | `100%` theo mục tiêu trong `TEAM.md` |
| Minh | L4 | `5/42×10 = 1,190` | `2/43×10 = 0,465` | `≤0,30` (mục tiêu dùng theo chỉ đạo của lead) | `81,5%` · chưa đạt mục tiêu |

Theo yêu cầu của lead, báo cáo áp dụng các mục tiêu đã đề xuất trong `member_report_v0.md` cho Huy và Minh để hoàn thiện phép tính; đây không phải lời xác nhận cá nhân thay mặt hai thành viên. Với số lượng hộp thay đổi giữa các vòng, bảng dùng đúng số hộp snapshot T của từng vòng; các tỉ lệ đã chuẩn hóa trên 10 hộp. Kết quả vòng 2 là số lỗi có trong audit hiện có, không đại diện lỗi chưa được ghi.

## Ghi chú audit vòng 2

Audit hiện có 15 dòng: 11 dòng `nguon_loi=T` và 4 dòng `nguon_loi=K1`. Trong 11 dòng `T`: Huy/L1 có 3 E3, Khai/L2 có 2 lỗi (E2, E3), Khanh/L3 có 4 E2, Minh/L4 có 2 E3. Bốn dòng `K1` do Minh ghi ở lượt K2 của L3, kết luận đáy bản T của bốn hộp L3 là đúng, trái với bốn dòng E2 tính cho Khanh; kết quả `0,364` của Khanh chờ Huy xác nhận. Bốn lỗi L3 được gắn cờ bởi `R_DAY` trước khi sửa và được ghi `co_bi_script_co=1`. Việc rà Data-VF cho bốn ca L3 có AI hỗ trợ theo coach cho phép; chi tiết tọa độ và thay đổi z ở `audit_log_r2.csv`.

Đã có đủ 12 tệp snapshot vòng 2 theo tên. Tuy nhiên, `r2_L4_K2.csv` trùng nội dung với `r2_L4_K1.csv` (`r2_L3_K2.csv` đã khác K1 ở bốn hộp sau lượt K2 của Minh). Vì vậy, tệp L4 đã đủ mặt nhưng chưa chứng minh độc lập lượt kiểm cuối của K2; cần reviewer tương ứng xác nhận trước khi khóa v1 để QC5/Gold. Lab yêu cầu khóa đúng bộ K2 trước QC5 (`ngay-24/lab-24.md`, mục T7–T9; `SUBMISSION.md`, phần QC 5).


