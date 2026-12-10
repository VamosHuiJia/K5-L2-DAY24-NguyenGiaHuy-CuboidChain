# Gold report · Day 24 · Nhóm N15

## Trạng thái báo cáo

Khung báo cáo và cách tính đã được điền theo rubric. **Các kết quả Gold thực tế đang chờ coach chiếu**; nhóm chưa nhận F1, số lỗi hình học hay bảng chuyển tiếp. Không suy ra Gold từ nhãn của nhóm, không dùng nguồn Gold ngoài buổi và không đưa nhãn/box Gold thô vào fork. Theo `SUBMISSION.md`, tệp này chỉ chép các số coach công bố.

**Bộ nhãn được coach yêu cầu dùng:** snapshot v1 sau K2, cùng bộ đã khóa để QC5 (`snapshots/r2_L1_K2.csv` … `r2_L4_K2.csv`). Trạng thái nguồn hiện tại: `r2_L3_K2.csv` và `r2_L4_K2.csv` giống K1 theo byte; cần xác nhận nguồn gốc lượt K2 trước khi coi là phiên bản độc lập đã khóa.

## 1. Ghép cặp và F1 · tối đa 15 điểm

Ghép một box dự đoán với Gold khi **đúng lớp** và `BEV-IoU ≥ 0,50`. Cặp có `0,50 ≤ BEV-IoU < 0,70` vẫn được tính vào F1; ghi riêng số cặp này là E7 khi tính hình học. Với mỗi lớp, `F1 = 2TP / (2TP + FP + FN)`. F1 trọng số dùng số box Gold của từng lớp làm trọng số:

`F1_trọng_số = Σ(F1_lớp × N_Gold_lớp) / Σ(N_Gold_lớp)`

`Điểm_F1 = 15 × clamp((F1_trọng_số − 0,50) / 0,35, 0, 1)`

| Lớp | N Gold | TP | FP | FN | F1 lớp | N cặp IoU 0,50–<0,70 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Car | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach |
| Truck | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach |
| Bus | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach |
| Cyclist | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach |
| Pedestrian | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach | Chờ coach |
| **Tổng / trọng số** | **Chờ coach** | **Chờ coach** | **Chờ coach** | **Chờ coach** | **F1 trọng số: chờ coach** | **Chờ coach** |

**Điểm F1 do coach chiếu /15:** Chờ coach. Ngưỡng rubric: F1 trọng số `≤0,50` → 0 điểm; `≥0,85` → 15 điểm; giữa hai ngưỡng tính tuyến tính theo công thức trên.

## 2. Hướng đầu · tối đa 4 điểm

Một ca ngược đầu là góc lệch hướng **lớn hơn 90°**. Chỉ nhập số ca coach công bố.

| Số ca ngược đầu | Điểm theo rubric |
| ---: | ---: |
| 0 | 4 |
| 1 | 3 |
| 2 | 1 |
| ≥3 | 0 |
| **Số ca của nhóm / điểm được coach chiếu** | **Chờ coach / Chờ coach** |

## 3. Đáy và kích thước · tối đa 4 điểm

| Chỉ số | Cách tính / điều kiện điểm tối đa | Kết quả coach | Điểm coach |
| --- | --- | ---: | ---: |
| Sai số đáy trung bình | `mean(|z_đáy_dự đoán − z_đáy_Gold|)`; điều kiện tối đa `≤0,20 m` | Chờ coach | Chờ coach |
| Sai số kích thước trung bình | Với từng cặp lấy `max(|Δl|/l_Gold, |Δw|/w_Gold, |Δh|/h_Gold)`, rồi lấy trung bình; điều kiện tối đa `≤15%` | Chờ coach | Chờ coach |
| Cặp đúng lớp dùng tính hình học | Cặp đúng lớp và `BEV-IoU ≥0,50`; ghi riêng cặp `0,50–<0,70` là E7 | Chờ coach | — |
| **Điểm đáy + kích thước** | **Không có cặp đúng lớp ghép được thì cả hai mục hình học bằng 0. Phần chia điểm trung gian dùng đúng số coach công bố, không tự đặt thêm thang điểm.** | **Chờ coach** | **Chờ coach /4** |

## 4. Chuyển tiếp giữa các lượt

Coach đối chiếu một cặp `T → K1` hoặc `K1 → K2` trên cùng frame/box và Gold. Ghi số theo định nghĩa: **bắt thật** = sai → đúng; **gây thêm** = đúng → sai; **bỏ lọt** = sai → sai. Snapshot và audit dùng để dẫn ra ít nhất một ca các lượt giữ nguyên nhưng Gold cho thấy vẫn sai.

| Cặp lượt được chiếu | Bắt thật (sai→đúng) | Gây thêm (đúng→sai) | Bỏ lọt (sai→sai) | Frame/ID bằng chứng |
| --- | ---: | ---: | ---: | --- |
| Chờ coach chọn / công bố | Chờ coach | Chờ coach | Chờ coach | Chờ coach |

## 5. Tổng điểm Gold

| Thành phần | Tối đa | Kết quả |
| --- | ---: | ---: |
| F1 theo lớp, trọng số theo số Gold | 15 | Chờ coach |
| Hướng đầu | 4 | Chờ coach |
| Đáy và kích thước | 4 | Chờ coach |
| **Tổng đối chiếu Gold** | **23** | **Chờ coach** |

## 6. Ba nhận xét có số cần chốt tại T8

1. **Lỗi còn sót sau v1:** nêu lớp/loại lỗi, số lượng và frame/ID theo Gold; hiện chờ bảng coach.
2. **Thao tác kiểm gây thêm lỗi:** nêu lượt và số chuyển tiếp `đúng→sai`, dẫn frame/ID; nêu cách phòng tránh theo guideline; hiện chờ coach chọn cặp và số liệu.
3. **Pre-label sai nhưng cả nhóm không sửa:** nêu frame/ID, loại sai và bằng chứng Gold; hiện chờ đối chiếu Gold.

Không thể điền ba nhận xét bằng số trước khi có Gold; điền suy đoán sẽ vi phạm yêu cầu chỉ dùng bảng coach chiếu và có nguy cơ bị trừ điểm vì kết luận thiếu số liệu.

## Lưu ý chấm và bảo vệ dữ liệu

- Rubric cho phép coach điều chỉnh điểm quy trình cá nhân nếu quan sát thấy thành viên không tham gia; ghi lý do do coach công bố.
- Các trường hợp rubric nêu có thể bị trừ điểm: kết luận thiếu số liệu (`−5/câu`, tối đa `−10`), đổi quy tắc ngoài quy trình (`−5`), xếp hạng người kiểm (`−5`). Không xếp hạng thành viên trong báo cáo.
- Không dùng Gold từ nguồn ngoài buổi. Fork chỉ giữ số coach chiếu và văn bản; không đưa Gold raw labels/boxes vào `ket-qua/`.
- Checkpoint `labkit` chỉ soát hồ sơ và cấu trúc tệp; nó không sinh nhãn Gold, F1 hoặc số lỗi Gold thay cho bảng coach.

## Căn cứ yêu cầu

- `../RUBRIC.md`, mục **Đối chiếu Gold**: ghép cặp/F1, ngưỡng BEV-IoU, cách quy điểm F1, hướng đầu, sai đáy/kích thước và các lưu ý trừ điểm.
- `../docs/lab-day24.html`, **T8 · Mở gold ẩn**: coach chiếu kết quả trên snapshot K2 khóa ở T7; nhóm ghi F1 theo lớp/trọng số, hình học, các chuyển tiếp và ba nhận xét có số.
- `../SUBMISSION.md`, phần **Cuối buổi**: nộp `gold_report.md`; chỉ ghi số từ bảng coach chiếu, không đưa Gold thô vào fork.
- `../SUBMISSION.md`, hướng dẫn checkpoint: lệnh `labkit` là bước soát hồ sơ sau khi hoàn thiện, không phải công cụ chấm Gold.
- `../ngay-24/lab-24.md`, **T8–T9**: ghi số coach công bố vào báo cáo và hoàn thiện `present.pdf` đủ 5 slide.
