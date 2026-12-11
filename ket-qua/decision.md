# QC5 · Quyết định lô

## Quyết định: **HOLD**

**QA lead được phân công:** Đoàn Quang Minh (`Minh`). Bản ghi này do nhóm xác nhận thực hiện theo phân công QA lead.

### Căn cứ và kết quả hiện có

| Hạng mục | Kết quả |
| --- | ---: |
| Mẫu cuboid | 60 hộp duy nhất; 15 mỗi phần L1–L4 |
| Truck/Bus trong mẫu | 4 |
| Hộp cách 30–50 m | 18 |
| Đánh giá hộp | 57 `dat`; 3 `chua_phan_xu`; 0 lỗi đã xác minh |
| Quét frame | 8/8 frame, ít nhất 2 mỗi phần |
| Frame không thấy E5 rõ | 6 |
| Frame có ứng viên E5 chờ phân xử | 2: L2 `s01f28`, L2 `s03f53` |
| Hộp thuộc frame khó coach chỉ định | Chưa xác định; danh sách coach chưa có |

Seed lấy mẫu: `2415`. Mẫu lấy từ các tệp K2 vòng 2 hiện có trong `snapshots/`. Ba hộp chờ (Q08, Q22, Q26) được liệt kê trong `qc5.csv`; các ứng viên E5 và bằng chứng camera nằm trong `qc5-frames.csv`. Không tính ca chưa xác minh thành lỗi.

### Vì sao chưa thể Release

1. Coach chưa cung cấp danh sách frame khó, nên chưa thể xác nhận hạn ngạch ít nhất 6 hộp thuộc frame khó trong 60 hộp mẫu.
2. Còn 3 hộp thưa điểm và 2 frame có ứng viên thiếu người/vật chờ kiểm tra phạm vi, point cloud và ghép cuboid tại CVAT. Chưa đủ căn cứ để gán mức lỗi hoặc kết luận E5.
3. `r2_L4_K2.csv` đang trùng nội dung với K1 (`r2_L3_K2.csv` đã khác K1 sau lượt K2 của Minh); cần xác nhận lịch sử lượt K2 trước khi khóa bộ v1 dùng nghiệm thu/Gold.

Vì vậy, chưa kết luận tỷ lệ lỗi chính cuối cùng và chưa ký Release/Rework. Chưa có lỗi nặng hoặc E5 nào được xác minh trong phiếu hiện tại; điều đó không đồng nghĩa lô đã đạt.

### Việc cần đóng để tính lại

- Nhận danh sách frame khó coach chỉ định; kiểm tra đủ hạn ngạch và lấy mẫu lại nếu cần.
- Đối chiếu 3 hộp `chua_phan_xu` và 2 ứng viên frame với CVAT/point cloud, cập nhật mã lỗi, mức và bằng chứng chỉ khi đã xác minh.
- Xác nhận snapshot K2 L4 có phải kết quả kiểm độc lập; nếu có sửa, lưu phiên bản mới và chạy lại QC trên đúng bộ v1.
- Tính lại quyết định; QA lead ký sau khi dữ liệu và hạn ngạch đầy đủ.

### Dẫn chứng yêu cầu

- `../SUBMISSION.md`, bảng **QC 5**: yêu cầu hai CSV QC và `decision.md` hoặc `qc5.pdf`; bản trình bày chỉ dùng bảng/biểu đồ/sơ đồ.
- `../docs/lab-day24.html`, T7 và mục **8.5 · QC5**: mẫu ≥60 hộp, ≥10 mỗi phần, ≥6 hộp ở frame khó coach chỉ định; quét frame tìm E5; ca chờ hoặc thiếu hạn ngạch dẫn đến Hold.
- `../ngay-24/lab-24.md`, **T7–T9 · Nghiệm thu và bàn giao**: khóa bộ K2, điền hai mẫu CSV và lập memo quyết định.
