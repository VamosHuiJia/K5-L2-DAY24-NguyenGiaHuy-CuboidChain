# TEAM · Day 24 · CuboidChain

- Tên nhóm/repo: `K5-L2-DAY24-NguyenGiaHuy-CuboidChain`.
- Khóa / Level: K5 / L2. Mã lớp chi tiết: chờ xác nhận.
- Lead: Nguyễn Gia Huy.
- Mã nhóm: **N15**. SEED chọn frame: **15**, lấy từ hai số cuối MSSV `2A202603215` của Nguyễn Gia Huy theo chỉ định của lead.
- Nguồn phân frame: nhóm tự chọn từ Data-VF theo yêu cầu của lead; không ghi là danh sách do coach cấp. Dấu vết chọn nằm trong `ket-qua/session.md`.
- Trạng thái: vòng 1 có đủ 16 snapshot và vòng 2 có 12/12 tệp T/K1/K2. QC5 đã có mẫu 60 hộp và quét 8 frame; quyết định đang **Hold** do thiếu frame khó coach chỉ định và còn hộp/frame chờ phân xử. Hai K2 L3/L4 trùng K1, cần xác nhận lượt kiểm trước khi khóa v1. Gold đang Pending; `present.pdf` là bản nháp.

## 1. Thành viên và trách nhiệm chính

| STT | Thành viên | MSSV | Bí danh dùng trong lịch/audit | Trách nhiệm chính |
| --- | --- | --- | --- | --- |
| 1 | Nguyễn Gia Huy | 2A202603215 | Huy | Lead nhóm, Script lead kiêm điều phối theo hướng dẫn nhóm 4 người |
| 2 | Mai Quang Khải | 2A202603204 | Khai | Guideline owner: quy tắc, mã lỗi, đề xuất thay đổi và changelog |
| 3 | Nguyễn Quốc Khánh | 2A202603238 | Khanh | Audit lead: gom audit/snapshot, báo cáo điểm yếu và cải thiện |
| 4 | Đoàn Quang Minh | 2A202603228 | Minh | QA lead: lấy mẫu QC5, quét frame tìm vật thiếu và quyết định lô |

Vai phụ trách không thay thế việc gán và kiểm. Mỗi người đều làm tác giả, K1 và K2 trong cả hai vòng. Dùng bí danh/mã vai khi mô tả lỗi; không xếp hạng thành viên.

## 2. Phần việc và lịch kiểm chéo

Theo chỉ định của lead, nhóm tự chọn **24 frame khác nhau** từ 300 frame Data-VF bằng Python `random.Random(15).sample(population, 24)`. Population xếp sequence_01…05, rồi BIN theo tên tăng dần trong từng sequence; mã frame dùng chỉ số từ 0 theo công cụ lab. Giữ nguyên thứ tự lấy mẫu và chia liên tiếp 6 frame cho L1–L4. T là tác giả; K1 và K2 là hai người kiểm khác nhau, không trùng T. Task ở máy tác giả; người kiểm sang máy đó, không chuyển task.

| Phần việc | T / máy giữ task | K1 vòng 1 | K2 vòng 1 | K1 vòng 2 | K2 vòng 2 | Frame |
| --- | --- | --- | --- | --- | --- | --- |
| L1 | Huy | Khai | Khanh | Khanh | Khai | `s02f46` `s01f05` `s05f26` `s01f18` `s02f20` `s03f02` |
| L2 | Khai | Khanh | Minh | Minh | Khanh | `s01f08` `s01f28` `s02f15` `s04f08` `s01f59` `s03f53` |
| L3 | Khanh | Minh | Huy | Huy | Minh | `s04f58` `s04f02` `s03f23` `s04f20` `s03f14` `s03f56` |
| L4 | Minh | Huy | Khai | Khai | Huy | `s02f57` `s02f45` `s04f01` `s03f40` `s02f54` `s03f36` |

Vòng 2 giữ tác giả và frame, đổi chỗ K1/K2. Thứ tự thành viên trong hai lệnh phải giống nhau:

```powershell
python scripts/session.py local/frames.txt Huy Khai Khanh Minh --out ket-qua/schedule.csv
python scripts/session.py local/frames.txt Huy Khai Khanh Minh --round 2 --out ket-qua/schedule_r2.csv
```

Đã lưu danh sách thật tại `local/frames.txt`, 4 danh sách con tại `local/frames_L1.txt`…`local/frames_L4.txt`, và tạo hai lịch trong `ket-qua/`. SHA256 danh sách frame: `32c6b632eeed4e16ba250c8f400a86093334c2e6d532ff4e0a7923d9597d6fb2`. `session.md` lưu cách chọn, hai lịch và các task ID còn chờ tạo. SEED 15 hiện chỉ dùng chọn frame; seed lấy mẫu QC sẽ được ghi riêng khi nghiệm thu.

Căn cứ: `docs/lab-day24.html`, mục 3 và mục 7 yêu cầu 6 frame/người, vai T/K1/K2 và dấu vết phiên; `ngay-24/lab-24.md`, mục T1–T3 hướng dẫn tạo lịch, vòng 2 đổi K1/K2. Việc tự chọn mã nhóm/SEED/frame là chỉ định của lead trong chat, thay cho nguồn danh sách coach trong tài liệu gốc.

## 3. Phân công sản phẩm theo chặng

Mốc giờ dưới đây là lịch mẫu 14:00–18:00 của repo; dùng lịch coach công bố nếu có thay đổi.

| Chặng | Chủ trì | Việc và sản phẩm phải bàn giao |
| --- | --- | --- |
| Chuẩn bị / T1, 14:00–14:30 | Huy + Khai | Huy xác nhận fork Public, collaborator, môi trường và lịch 24 frame; Khai dẫn viết `guideline_v0.md` ≤1 trang, ≥5 Rule ID đo được về che khuất, thưa điểm, hướng đầu, đáy và Car/Truck; cả nhóm thử 2 frame. Khánh giữ `session.md`. |
| T2, 14:30–14:45 | Cả 4; Huy điều phối | Chọn chung cấu hình Day 14 theo chi phí sửa trên 1 frame nếu có cấu hình; nếu không, dùng mặc định. Mỗi tác giả tạo/kiểm task 3D của mình, chạy/nạp pre-label và xuất `r0_L<n>.csv` trước khi sửa. |
| T3, 14:45–15:30 | Cả 4; Khanh gom hồ sơ | Thực hiện T → K1 → K2, khoảng 15 phút/lượt. Sau mỗi lượt lưu và xuất snapshot trước khi chuyền. K1/K2 ghi audit theo từng lỗi; K2 kiểm cả lỗi K1 gây thêm và soi lại ít nhất 3 hộp. Khánh gom `audit_log_r1.csv`, đối chiếu ID với snapshot. |
| T4, 15:30–16:05 | Huy; cả nhóm đóng góp luật | Tích hợp `ket-qua/checks.py` ≥6 luật, chạy `script_eval.py` trên toàn bộ snapshot T/K1, phân tích cờ đúng/nhầm; viết `script_report.md` với recall/precision, tử số/mẫu số và minh họa từng luật mới. |
| T5, 16:05–16:25 | Khanh + Khai | Khánh chạy `audit_report.py`, làm `member_report_v0.md`; mỗi người chốt 1 điểm yếu, 1 hành động và chỉ số/mục tiêu. Khải gom ≥3 đề xuất vào `cr_form.csv`, trình coach duyệt ≥1, chuẩn bị guideline v1 có changelog liên kết mã đề xuất. |
| Đổi yêu cầu, 16:25–16:30 | Khai + Huy | Tiếp nhận đơn coach chọn, ghi đề xuất/duyệt; Khải cập nhật guideline, Huy cập nhật luật và lịch vòng 2. Ghi rõ phạm vi nghiệm thu nếu coach thay đổi. |
| T6, 16:30–17:10 | Cả 4; Huy giữ cổng script | Làm 3 lượt theo lịch vòng 2 từ bản K2 vòng 1. Mỗi lượt chạy kiểm trên bản vừa lưu, xử lý cờ hoặc ghi lý do giữ lại trước khi chuyền; xuất snapshot. Khánh gom `audit_log_r2.csv` có `co_bi_script_co`, đo lại và hoàn thiện `member_report_v1.md`. |
| T7, 17:10–17:20 | Minh; cả nhóm kiểm mẫu | Khóa bộ v1, guideline và mốc commit. Minh lập mẫu ≥60 hộp có hạn ngạch và lịch quét frame; gom `qc5.csv`, `qc5-frames.csv`, ký `decision.md` hoặc `qc5.pdf` theo luật quyết định. |
| T8, 17:20–17:35 | Khanh; cả nhóm đối chiếu | Chỉ dùng số coach công bố để viết `gold_report.md`: F1 theo lớp/có trọng số, hướng/đáy/kích thước, bắt thật/gây thêm/bỏ lọt và 3 nhận xét có số. Huy tổng hợp chi phí sửa, hiệu suất; không đưa Gold thô vào fork. |
| T9 và nộp, 17:35–18:00 | Huy điều phối; cả 4 trình bày | Gom `present.pdf` đủ 5 slide; mỗi người làm exit ticket riêng. Huy kiểm cấu trúc và danh sách tệp trước khi commit/push; từng thành viên nộp URL fork lên LMS. |

## 4. Việc riêng và bàn giao của từng người

| Thành viên | Sản phẩm chịu trách nhiệm chính | Đóng góp sprint dự kiến | Phần slide phụ trách |
| --- | --- | --- | --- |
| Huy | `checks.py`, `script_report.md`, lịch và bộ slide cuối; phối hợp Khánh ghi `session.md` | Tích hợp 3 luật mẫu + ≥3 luật mới; đo hai vòng; kiểm công thức chi phí sửa/hiệu suất và quy trình nộp | Slide 1: frame/pre-label; slide 2: dây chuyền; gom slide 4 |
| Khai | `guideline_v0.md`, `guideline_v1.md`, `cr_form.csv` | Đề xuất luật lệch trục so với cụm điểm nếu audit có căn cứ; không dùng trục điểm đơn thuần để khẳng định đầu/đuôi, phải kiểm camera | Nội dung quy tắc/đổi yêu cầu ở slide 2 và 3 |
| Khanh | Hai audit, bộ snapshot đầy đủ, hai `member_report`, `gold_report.md` | Đề xuất luật hộp trùng/chồng lấn theo BEV-IoU, phân tích trường hợp hai vật thật đứng sát nhau | Slide 3: điểm yếu → hành động → số trước/sau |
| Minh | Hai CSV QC5, memo quyết định và kế hoạch lấy mẫu/quét frame | Đề xuất luật hộp nghi ma kết hợp ít điểm và mặt đất; khác luật đếm điểm mẫu, phải kiểm ca che khuất thật | Slide 5: quyết định và bài học Gold; góp ví dụ slide 4 |

Ba luật trên là hướng phân công, chưa phải kết quả đã triển khai. Chọn/chỉnh luật theo lỗi audit thật; mỗi luật mới cần ít nhất 1 ca bắt đúng. Nếu thiếu ca thật, dùng ca tự tạo và tách khỏi số đo. Không đưa dữ liệu VF vào AI; tuân thủ điều kiện coach cho phép dùng AI và ghi cách kiểm lại gợi ý.

### Chốt mục tiêu cá nhân trước vòng 2

Audit vòng 1 và audit vòng 2 đã có. Theo yêu cầu của lead, các mục tiêu đã đề xuất cho Huy và Minh được dùng để hoàn thiện bảng; không ghi đây là xác nhận cá nhân của hai thành viên. Tỷ lệ được chuẩn hóa theo 10 hộp của snapshot T từng vòng.

| Thành viên | Điểm yếu có số từ vòng 1 | Một hành động đo được | Chỉ số / đơn vị / mẫu số | Baseline vòng 1 | Mục tiêu vòng 2 | Kết quả vòng 2 |
| --- | --- | --- | --- | --- | --- | --- |
| Huy | L1 có 4 lỗi đáy E2 trên 67 hộp = 0,60 lỗi E2/10 hộp (`4/67×10`) | Chạy `checks.py` (R_DAY) và rà đáy/mặt đường cùng mép nóc ở Side trên 100% hộp L1 trước khi chuyền (`DX-01`, T6) | Lỗi E2 đã audit / 10 hộp L1 trong snapshot T | 0,60 | ≤ 0,20 | 0,00 (`0/66×10`); đạt mục tiêu 100% |
| Khai | Vòng 1 có 12 lỗi tác giả trên 87 hộp L2 (4 E2, 2 E3, 6 E6 vượt 50 m) = 1,38 lỗi/10 hộp | Chạy cổng `checks.py` + lọc ≤ 50 m và soi đồng thời đáy & nóc ở góc Side trước khi chuyền (`DX-01`, `DX-02`) | Số lỗi tác giả / 10 hộp L2 | 1,38 | ≤ 0,30 | 0,21 (2 lỗi / 95 hộp; đạt 100% mục tiêu) |
| Khanh | Vòng 1 có 28 lỗi tác giả trên 124 hộp L3 (E6=12, E8=9, E2=4, E4=2, E3=1) = 2,26 lỗi/10 hộp | Chạy cổng `checks.py` lọc ≤ 50 m + rà mép nóc/đáy (`DX-01`) và `occluded=1` theo camera (`DX-04`) trước khi xuất `r2_L3_T.csv` | Số lỗi tác giả / 10 hộp L3 | 2,26 | ≤ 0,40 | 0,36 (4 lỗi / 110 hộp; đạt 100% mục tiêu, số đo tạm tính) |
| Minh | L4 có 5 lỗi tác giả trên 42 hộp = 1,19 lỗi/10 hộp; trong đó E3=2/42 hộp (`0,48 E3/10`) | Chạy `checks.py`; rà kích thước/nóc ở Side/Top và quét camera đủ 6 frame L4 để tìm vật thiếu trước khi xuất snapshot (`DX-01`, `DX-03`, T4/T6/T7) | Tổng lỗi tác giả đã audit / 10 hộp L4 trong snapshot T | 1,19 | ≤ 0,30 | 0,47 (`2/43×10`); đạt 81,5% mức cải thiện, chưa chạm mục tiêu |

Nguồn số liệu: `ket-qua/member_report_v0.md`, `ket-qua/member_report_v1.md`, `ket-qua/audit_report_r1.json`, hai audit log và snapshot `r1_L<n>_T.csv` / `r2_L<n>_T.csv`. Căn cứ quy trình: `docs/lab-day24.html`, T4/T6/T7; `ngay-24/lab-24.md`, T4–T7; `RUBRIC.md`, Cách tính 7 điểm cải thiện.

Hai vòng dùng cùng định nghĩa, đơn vị và cơ sở so sánh, ví dụ số lỗi/10 hộp. Mục tiêu phải khác baseline. Mức đạt = `(kết quả vòng 2 − baseline) / (mục tiêu − baseline)`, chặn trong [0,1]; điểm cải thiện nhóm = 7 × trung bình mức đạt của cả 4 người. Giữ nguyên, xấu đi hoặc thiếu số đo so sánh được thì thành viên đó đạt 0 ở mục này.

## 5. Điều kiện QC và hồ sơ dễ bỏ sót

- **28 snapshot thật:** mỗi L có r0, r1_T, r1_K1, r1_K2, r2_T, r2_K1, r2_K2; tổng 4 × 7. Đặt dưới `ket-qua/snapshots/`, không ghi đè bản cũ. Bản nhãn v0 = toàn bộ r1_K2; v1 = toàn bộ r2_K2.
- **Audit:** giữ đúng cột mẫu; mỗi lỗi một dòng, mức `nang/chinh/nhe`, nguồn `T/K1/PL`, bằng chứng và Rule ID hoặc tiêu chí đo. Mục tiêu ghi đủ mọi dòng; rubric yêu cầu ≥90% dòng có mã lỗi, mức và bằng chứng.
- **Đo script:** lượt kiểm 2 đối chiếu snapshot T, lượt 3 đối chiếu K1. Không đo recall trên K2 đã sửa lỗi. Bao gồm mọi phần việc, kể cả phần không có audit; giữ `null` và giải thích khi mẫu số bằng 0. Cờ không khớp audit cần xem lại trước khi coi là cờ nhầm.
- **Thay đổi guideline:** ≥3 đề xuất, coach duyệt ≥1; chỉ áp dụng đề xuất `da_duyet`. Changelog v1 liên kết mã đề xuất và người duyệt. Không đổi bằng miệng.
- **Mẫu QC mặc định trong 50 m:** ≥60 hộp duy nhất toàn nhóm, ≥10 mỗi L, ≥6 ở frame khó coach chỉ định, ≥1 Truck/Bus nếu có và có dải >30–50 m nếu có. Dự kiến 15 hộp/L khi dữ liệu cho phép; bốc ngẫu nhiên có seed trong từng nhóm mẫu. Nếu không đủ hạn ngạch, báo coach, không lặp hộp để đủ số.
- **Quét bổ sung:** chốt ≥1 frame/L, ưu tiên cả frame ít/không hộp để tìm E5; không thể phát hiện đầy đủ hộp thiếu bằng cách chỉ kiểm hộp đã có. Ghi riêng tỷ lệ frame có E5/frame đã quét.
- **Quyết định:** sau khi xác minh phiên bản/phạm vi, lỗi nặng hoặc E5 nặng đã xác minh → Rework; dữ liệu mâu thuẫn/thiếu thông tin → Hold; thiếu hạn ngạch → Hold; lỗi chính >5% hộp mẫu → Rework; quét chưa đủ/còn ca chờ phân xử → Hold; còn lại Release. Trong 60 mẫu, 3 lỗi chính =5%, 4 lỗi chính >5%. E5 trong ≤30 m là nặng.
- **Khóa bản v1:** cùng một bộ K2 vòng 2 phải dùng cho QC và so Gold. Nếu có sửa sau quyết định, ghi phiên bản mới và kiểm lại; không thay âm thầm bộ đã khóa.
- **Thách thức không có điểm bonus riêng:** đơn A/B ở phút 145 do coach chọn; nhóm không tự áp dụng. Đơn A đổi phạm vi còn 30 m và siết sai số; đơn B tách Cyclist thành người/xe nếu công cụ hỗ trợ. Vì phần QC mặc định ghi 50 m, phải xác nhận với coach phạm vi và cách nghiệm thu khi có đơn đổi yêu cầu.
- **Hiệu suất:** báo cuboid/giờ = số hộp v1 ×60 / số phút gán và kiểm cả hai vòng, ghi cách tính thời gian; báo số hộp trong 30 m trước/sau. Không có điểm hiệu suất riêng.
- **Trình bày:** vẫn nộp đủ 5 slide kể cả coach chỉ cho nói 3 slide. Mỗi kết luận có số; slide 4 có recall/precision, slide 5 có quyết định và bài học Gold.

## 6. Dữ liệu, phụ thuộc và việc còn chờ

- ZIP nguồn đã tìm thấy: `C:\Users\Admin\Downloads\Data-VF.zip` (602.346.287 byte). Danh mục ZIP có 5 sequence, mỗi sequence 60 BIN, 7 camera ×60 ảnh và 1 `calib.json`: tổng 300 BIN, 2.100 JPG, 5 JSON. Đây là kiểm danh mục, chưa xác nhận nội dung/calibration.
- Lead đã giải nén dữ liệu vào `Data-VF/` ở gốc repo. Đã kiểm tra trực tiếp đủ 5 sequence, 300 BIN, 2.100 JPG và 5 `calib.json`; không có BIN rỗng hoặc sai bội số 16 byte. Chưa xác nhận độ khớp camera–LiDAR/calibration. Truyền `Data-VF/` cho `--data-vf`, không truyền ZIP.
- Cần môi trường/repo Day 14 để tạo task và chạy PointPillars; repo Day 24 không thay thế các script đó. Trên máy Huy đã kiểm Python 3.11.9, nâng CVAT lên 2.84.0 và cài SDK 2.84.0 trong `.venv`; SDK đọc được phiên bản server, kiểm starter với Data-VF đạt. Chưa kiểm đăng nhập/API task bằng tài khoản, môi trường Day 14 hay máy của 3 thành viên còn lại. Căn cứ môi trường: `README.md`, mục Chuẩn bị nếu làm thực hành CVAT.
- Đã chốt N15 / SEED 15 / 24 frame theo chỉ định của lead. Còn chờ xác nhận frame khó, đơn đổi yêu cầu/duyệt CR, Gold cuối buổi và hạn nộp cụ thể. Không tự nhận frame đã chọn là frame khó do coach chỉ định.
- Fork Public chỉ chứa hồ sơ được phép. Không commit ZIP, BIN/PCD, camera, BEV, ảnh chụp CVAT, Gold thô hay thông tin đăng nhập. PDF chỉ dùng bảng/biểu đồ/sơ đồ. Dữ liệu giữ ở `data/` hoặc ngoài repo, nháp riêng ở `local/`.

## 7. Checklist bàn giao

- [x] `session.md`, hai lịch CSV, guideline v0/v1 và `cr_form.csv`.
- [x] Có đủ 28 tệp snapshot đúng tên và hai audit có bằng chứng. Ba tệp R2 mới tạo đã được ghi chú trong `ket-qua/session.md`; cần thành viên xác nhận lượt K1/K2 trước khi khóa bộ QC/Gold.
- [x] Có `checks.py`, `script_report.md`, `member_report_v0.md`, `member_report_v1.md`; `member_report_v1.md` còn tạm tính, chờ Huy/Minh xác nhận mục tiêu.
- [ ] `qc5.csv` đã rà 60 hộp (55 đạt, 5 chờ phân xử); `qc5-frames.csv` đã quét 8 frame (5 không thấy E5 rõ, 3 ứng viên E5 chờ phân xử). `decision.md` ghi Hold chưa ký vì thiếu danh sách frame khó coach chỉ định và còn ca chờ. `gold_report.md` để Pending theo phản hồi chưa có số Gold.
- [ ] `present.pdf` đã có 5 slide nháp, ghi rõ Hold/Pending; chưa phải bản chốt trước khi coach cung cấp frame khó và Gold. `ket-qua/TEAM.md` cần giữ đồng bộ với checklist này.
- [ ] Chạy `python -m labkit --checkpoint round-1`, `--checkpoint qc`, `--checkpoint submit` ở đúng mốc; công cụ chỉ soát hình thức, cần kiểm nội dung thủ công.
- [ ] Soát `git diff --cached --name-only` trước commit; kiểm fork mở được trong cửa sổ ẩn danh; cả 4 người nộp URL trang chính fork và làm exit ticket riêng.
- [ ] Hạn theo LMS/coach; nếu không có mốc riêng thì 23:59 giờ Việt Nam trong ngày lab, tính commit cuối trước hạn.

Nguồn yêu cầu: [hướng dẫn chi tiết](docs/lab-day24.html), [lệnh thực hành](ngay-24/lab-24.md), [rubric](RUBRIC.md), [quy định](RULES.md), [hồ sơ nộp](SUBMISSION.md), [checkpoints](CHECKPOINTS.md). Các đường dẫn này tính từ `TEAM.md` ở gốc repo.
