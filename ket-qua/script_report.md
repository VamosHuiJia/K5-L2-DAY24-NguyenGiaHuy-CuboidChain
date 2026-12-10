# Báo cáo đánh giá script vòng 1

## Căn cứ bài lab và cách đo

- `ngay-24/lab-24.md`, mục **T4–T6 · Sprint và cổng QC**: chép starter, thêm ít nhất ba hàm `rule_*`, đo trên snapshot `_T` và `_K1` theo mọi phần việc; không đo trên `_K2`. Tệp này cũng yêu cầu giữ `null` khi mẫu số bằng 0 và mở cờ không khớp bằng `bev_viz.py` trước khi gọi là cờ nhầm.
- `docs/lab-day24.html`, mục **T4 · Sprint script**: đầu ra gồm `checks.py` có ít nhất sáu luật và báo cáo recall/precision theo mã lỗi, số cờ và precision theo luật; nếu thiếu ca thật thì tách ví dụ tự tạo khỏi số đo.
- `ket-qua/TEAM.md`, dòng T4 và dòng Huy: Huy tích hợp script, chạy đánh giá và viết báo cáo.
- `ket-qua/guideline_v1.md`, các luật `R-K5-01` và `R-K5-06`: căn cứ cho cổng phạm vi/hộp ma và cờ kiểm tra hộp chồng lấn.

## Luật trong script

`checks.py` có sáu luật: ba luật mẫu (`R_DAY`, `R_SIZE`, `R_PTS`) và ba luật mới.

| Luật | Quy tắc gắn cờ | Ghi chú |
| --- | --- | --- |
| `R_DAY` | Đáy hộp cách ước lượng mặt đường quá `0,30 m` → `E2` | Luật mẫu; nền địa phương thưa điểm có thể làm ước lượng chưa ổn định. |
| `R_SIZE` | Một chiều nằm ngoài dải kích thước lớp với dung sai `±15%` → `E3` | Luật mẫu; cờ cần đối chiếu ảnh/view khi gần biên lớp. |
| `R_PTS` | Dưới `5` điểm trong cuboid → `E6` | Luật mẫu; không tự xóa hộp vì vật bị che khuất cũng có thể ít điểm. |
| `R_RANGE` | Tâm hộp có khoảng cách ngang lớn hơn `50 m` → `E6` | Luật mới; phù hợp phạm vi mặc định của `R-K5-01`. |
| `R_OVERLAP` | BEV-IoU với bất kỳ hộp khác đạt ít nhất `0,30` → `E6` | Luật mới; chỉ yêu cầu kiểm tra trùng lặp, không tự kết luận hai vật là một. Cả hai hộp đều được gắn cờ. |
| `R_GHOST` | Ít nhất `8` điểm trong hộp, dải cao độ không quá `0,12 m`, trung vị cách đáy không quá `0,18 m`, và độ trải theo hai trục hộp đạt `1,0 m × 0,45 m` → `E6` | Luật mới dạng sàng lọc mặt phẳng giống mặt đất; cần người xem lại, không tự xóa hộp. |

## Kết quả trên dữ liệu vòng 1

Đã chạy `scripts/script_eval.py` trên đủ 8 snapshot T/K1 của L1–L4, đúng lịch `schedule.csv`; không dùng snapshot K2.

| Mã lỗi | Audit đối chiếu được | Cờ | Khớp audit | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 | 6 | 0 | 0 | `0/6 = 0,000` | `null` (không có cờ) |
| E2 | 44 | 53 | 39 | `39/44 = 0,886` | `39/53 = 0,736` |
| E3 | 17 | 6 | 4 | `4/17 = 0,235` | `4/6 = 0,667` |
| E4 | 5 | 0 | 0 | `0/5 = 0,000` | `null` (không có cờ) |
| E6 | 22 | 15 | 15 | `15/22 = 0,682` | `15/15 = 1,000` |
| E8 | 62 | 0 | 0 | `0/62 = 0,000` | `null` (không có cờ) |

- **Tổng:** `58/156 = 0,372` recall; `58/74 = 0,784` precision tối thiểu.
- Precision là cận dưới theo `scripts/script_eval.py`: cờ không có trong audit có thể là lỗi người kiểm chưa ghi, nên không thể coi mặc định là dương tính giả.
- Có thêm `17` dòng audit E5 không ghép được hộp/ID trong snapshot; theo cách tính của script chúng được tách thành `audit_ngoai_mau`, không đưa vào mẫu số recall.
- Với các mã không có cờ, giữ `null` cho precision theo yêu cầu bài lab vì mẫu số bằng `0`.

### Số cờ và precision theo từng luật

| Luật | Số cờ | Khớp audit | Precision tối thiểu |
| --- | ---: | ---: | ---: |
| `R_DAY` | 53 | 39 | `39/53 = 0,736` |
| `R_SIZE` | 6 | 4 | `4/6 = 0,667` |
| `R_RANGE` | 15 | 15 | `15/15 = 1,000` |
| `R_PTS` | 0 | 0 | `null` (không phát sinh cờ) |
| `R_OVERLAP` | 0 | 0 | `null` (không phát sinh cờ) |
| `R_GHOST` | 0 | 0 | `null` (không phát sinh cờ) |

### Ví dụ khớp audit trong dữ liệu

Ba ví dụ dưới đây được xem là khớp theo mã lỗi, frame và ID trong nhật ký vòng 1; đây là đối chiếu với audit của người kiểm, không phải kết luận từ Gold:

1. `R_DAY`: `r1_L1_T.csv`, `s01f05`, ID `35841`, E2; audit ghi đáy `-1,93 m`, đất `-2,25 m`, hở `+0,32 m`.
2. `R_SIZE`: `r1_L2_T.csv`, `s01f08`, ID `7813`, E3; audit ghi Car rộng `2,58 m`, vượt dải Car `[1,44; 2,42] m`.
3. `R_RANGE`: `r1_L2_T.csv`, `s01f08`, ID `7901`, E6; audit ghi khoảng cách `52,50 m`, vượt phạm vi `50 m` và hộp đã bị xóa.

### Ví dụ tự tạo cho luật mới chưa có ca thực

Trong 8 snapshot đã chạy, `R_OVERLAP` và `R_GHOST` không phát sinh cờ, nên không có ví dụ dữ liệu thật để xác nhận hai luật này. Theo hướng dẫn T4, dùng hai ca tự tạo dưới đây chỉ để minh họa hoạt động; **không cộng vào số đo**:

- `R_OVERLAP`: hai cuboid Car kích thước `4 × 2 m`, tâm lệch `0,5 m`; BEV-IoU là `0,778`. Script gắn E6 cho cả hai hộp để người kiểm tra xem có trùng thật hay là hai vật đứng gần nhau.
- `R_GHOST`: một cuboid có đáy ở `z=0`, bên trong có 8 điểm phẳng tại `z=0,05 m`, trải trên mặt bằng `3 × 1 m`. Ca tự tạo kích hoạt cờ E6 dạng mặt phẳng giống mặt đất. Đây là ví dụ hình học giả lập, không chứng minh một hộp cụ thể trong Data-VF là hộp ma.

### Cờ chưa khớp audit và việc cần Huy xác nhận

Có `16` cờ không khớp audit: `14` cờ E2 từ `R_DAY` và `2` cờ E3 từ `R_SIZE`. Chưa gọi các cờ này là cờ nhầm vì hướng dẫn yêu cầu mở đúng snapshot bằng `bev_viz.py` trước khi phân loại. Ảnh rà soát đã được dựng cục bộ tại `local/bev_review_r1/<snapshot>/` (6 thư mục, tổng cộng 16 ảnh); đây không phải tệp nộp. Người được Coach cho phép xem Data-VF cần xác nhận trực quan rồi mới phân loại. Hiện chưa ghi ví dụ cờ nhầm nào. Một số trường hợp để mở đầu rà soát là:

- `r1_L1_T.csv`, `s01f18`, ID `35854`, `R_DAY/E2`.
- `r1_L2_T.csv`, `s01f59`, ID `7909`, `R_SIZE/E3`.

## Kết luận

Điểm bắt audit tốt nhất trong lần đo này là `R_RANGE` (`15/15` cờ khớp); `R_DAY` bắt `39/44` lỗi E2 nhưng có 14 cờ chưa khớp cần Huy kiểm tra trực quan; `R_SIZE` bắt `4/17` lỗi E3 và còn 2 cờ chưa khớp. `R_PTS`, `R_OVERLAP`, `R_GHOST` không phát sinh cờ trong tập đo. Các luật chỉ tạo gợi ý kiểm tra; quyết định sửa/xóa hộp vẫn theo guideline và người kiểm.

## Tệp đo

Kết quả máy được lưu cục bộ, không đưa vào hồ sơ nộp: `local/script_eval_r1.json` và `local/script_eval_r1_flags.csv`. Có thể tái tạo bằng:

```powershell
.\.venv\Scripts\python.exe -X utf8 -B scripts\script_eval.py ket-qua\checks.py ket-qua\audit_log_r1.csv --snapshots ket-qua\snapshots --schedule ket-qua\schedule.csv --data-vf Data-VF --round 1 --flags-out local\script_eval_r1_flags.csv --out local\script_eval_r1.json
```
