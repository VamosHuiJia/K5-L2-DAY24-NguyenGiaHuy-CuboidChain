# Báo cáo đánh giá script vòng 1 và vòng 2

## Căn cứ bài lab và cách đo

- `ngay-24/lab-24.md`, mục **T4–T6 · Sprint và cổng QC**: dùng các snapshot `_T` và `_K1` trước khi sửa; không đo trên `_K2`; cờ không khớp cần mở bằng `bev_viz.py` trước khi kết luận.
- `docs/lab-day24.html`, mục **T4 · Sprint script**: `checks.py` có ít nhất sáu luật; báo recall/precision theo mã lỗi, số cờ và precision theo luật. Ví dụ tự tạo phải tách khỏi số đo.
- `ket-qua/TEAM.md`, mục T4 và phần việc của Huy: Huy tích hợp script, chạy đánh giá và viết báo cáo.

## Luật trong script

`checks.py` hiện có **7 luật**: ba luật mẫu và bốn luật bổ sung (`R_RANGE`, `R_GHOST`, `R_OVERLAP`, `R_YAW`). Cả bốn luật bổ sung chỉ gắn cờ để người xem lại; script không tự sửa hoặc xóa cuboid.

| Luật | Quy tắc gắn cờ | Ghi chú |
| --- | --- | --- |
| `R_DAY` | Đáy hộp cách ước lượng mặt đường quá `0,30 m` → `E2` | Luật mẫu; nền địa phương thưa điểm có thể làm ước lượng chưa ổn định. |
| `R_SIZE` | Một chiều nằm ngoài dải kích thước lớp với dung sai `±15%` → `E3` | Luật mẫu; cờ cần đối chiếu view/camera khi gần biên lớp. |
| `R_PTS` | Dưới `5` điểm trong cuboid → `E6` | Luật mẫu; không tự xóa hộp vì vật bị che khuất cũng có thể ít điểm. |
| `R_RANGE` | Tâm hộp có khoảng cách ngang lớn hơn `50 m` → `E6` | Phạm vi mặc định theo `R-K5-01`. |
| `R_GHOST` | Hộp không bị đánh dấu che khuất, có dưới `30` điểm và ít nhất `80%` điểm nằm dưới ước lượng mặt đất `+0,25 m` → `E6` | Heuristic để rà hộp ma; nếu không ước lượng được mặt đất thì dùng đáy hộp làm mốc. Cần người kiểm xác nhận. |
| `R_OVERLAP` | Hai hộp giao theo trục Z và BEV-IoU `≥ 0,30` → `E6` | Sàng lọc hộp có thể trùng; hai vật thật đứng sát nhau vẫn cần xem lại. |
| `R_YAW` | Xe `Car/Truck/Bus` thuôn rõ, đủ điểm; trục PCA cụm điểm lệch yaw hộp trên `30°` theo modulo `180°` → `E1` | Trục PCA chỉ là gợi ý hướng; không đủ để xác định đầu/đuôi xe. |

## Kết quả trên dữ liệu vòng 1

Đã chạy `scripts/script_eval.py` trên đủ **8 snapshot T/K1** của L1–L4 theo `schedule.csv`; không dùng snapshot K2. Đối chiếu khóa `(snapshot, frame, box_id, mã lỗi)`:

| Mã lỗi | Audit đối chiếu được | Cờ | Khớp audit | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 | 6 | 7 | 1 | `1/6 = 0,167` | `1/7 = 0,143` |
| E2 | 44 | 53 | 39 | `39/44 = 0,886` | `39/53 = 0,736` |
| E3 | 17 | 6 | 4 | `4/17 = 0,235` | `4/6 = 0,667` |
| E4 | 5 | 0 | 0 | `0/5 = 0,000` | `null` (không có cờ) |
| E6 | 22 | 15 | 15 | `15/22 = 0,682` | `15/15 = 1,000` |
| E8 | 62 | 0 | 0 | `0/62 = 0,000` | `null` (không có cờ) |

- **Tổng:** `59/156 = 0,378` recall; `59/81 = 0,728` precision tối thiểu.
- Precision là cận dưới: cờ không có trong audit có thể là lỗi người kiểm chưa ghi, nên chưa thể gọi mặc định là cờ nhầm.
- Có thêm `17` dòng audit E5 không ghép được cuboid/ID trong snapshot; chúng nằm ngoài mẫu số recall của script.
- Khi số cờ bằng `0`, precision để `null` vì mẫu số bằng `0`.

### Số cờ và precision theo từng luật

| Luật | Số cờ | Khớp audit | Precision tối thiểu |
| --- | ---: | ---: | ---: |
| `R_DAY` | 53 | 39 | `39/53 = 0,736` |
| `R_RANGE` | 15 | 15 | `15/15 = 1,000` |
| `R_SIZE` | 6 | 4 | `4/6 = 0,667` |
| `R_PTS` | 0 | 0 | `null` (không phát sinh cờ) |
| `R_GHOST` | 0 | 0 | `null` (không phát sinh cờ) |
| `R_OVERLAP` | 0 | 0 | `null` (không phát sinh cờ) |
| `R_YAW` | 7 | 1 | `1/7 = 0,143` |

### Ví dụ khớp audit theo dữ liệu

Các ví dụ dưới đây khớp theo mã lỗi, frame và ID; điều đó không thay thế xác nhận hình học bằng người kiểm:

1. `R_DAY`: `r1_L1_T.csv`, `s01f05`, ID `35841`, E2; audit ghi đáy `-1,93 m`, đất `-2,25 m`, hở `+0,32 m`.
2. `R_RANGE`: `r1_L2_T.csv`, `s01f08`, ID `7901`, E6; audit ghi khoảng cách `52,50 m`, vượt phạm vi `50 m`.
3. `R_YAW`: `r1_L2_K1.csv`, `s02f15`, ID `7865`, E1; audit ghi hướng xe sai và trả yaw về `1,5379 rad`. Ghi chú audit đồng thời cảnh báo cụm điểm chỉ thấy phần cuối xe, không dùng riêng cờ PCA để kết luận đầu/đuôi.

### Ví dụ tự tạo cho luật mới chưa có ca thực

Trong 8 snapshot T/K1, `R_GHOST` và `R_OVERLAP` không phát sinh cờ; hai ví dụ dưới đây chỉ minh họa hoạt động, **không tính vào số đo**:

- `R_OVERLAP`: hai cuboid Car `4 × 2 m` cùng cao độ, tâm lệch `0,5 m`; BEV-IoU là `0,778`. Script gắn E6 để người kiểm xác định hộp trùng hay hai vật thật đứng gần nhau.
- `R_GHOST`: một cuboid có đáy ở `z=0`, không bị đánh dấu che khuất, chứa 8 điểm phẳng ở `z=0,05 m` trên mặt bằng `3 × 1 m`. Ca giả lập thỏa điều kiện ít điểm/gần đất và tạo cờ E6; không chứng minh hộp ma nào trong Data-VF.

### Cờ chưa khớp audit và phần chờ người kiểm

Có `16` cờ không khớp audit: `14` cờ E2 từ `R_DAY` và `2` cờ E3 từ `R_SIZE`. Chưa gọi các cờ này là cờ nhầm vì hướng dẫn yêu cầu mở đúng snapshot bằng `bev_viz.py` trước khi phân loại. Ảnh rà soát đã được dựng cục bộ tại `local/bev_review_r1/<snapshot>/` (6 thư mục, tổng cộng 16 ảnh); đây không phải tệp nộp. Người được Coach cho phép xem Data-VF cần xác nhận trực quan rồi mới phân loại. Hiện chưa ghi ví dụ cờ nhầm nào. Một số trường hợp để mở đầu rà soát là:

- `r1_L1_T.csv`, `s01f18`, ID `35854`, `R_DAY/E2`.
- `r1_L2_T.csv`, `s01f59`, ID `7909`, `R_SIZE/E3`.
- `r1_L3_K1.csv`, `s04f02`, ID `7228`, `R_YAW/E1`.

## Kết luận

`R_RANGE` có precision tối thiểu cao nhất (`15/15`), còn `R_DAY` bắt `39/44` lỗi E2. `R_YAW` mới khớp `1/7` cờ và cần được người kiểm xem lại trước khi dùng làm cổng; 22 cờ chưa khớp audit vẫn đang chờ rà soát. Không dùng kết quả này để tự động sửa/xóa hộp.

## Tệp đo

Kết quả và cờ máy được lưu cục bộ, không đưa vào hồ sơ nộp: `local/script_eval_r1.json` và `local/script_eval_r1_flags.csv`. Tái tạo bằng:

```powershell
.\.venv\Scripts\python.exe -X utf8 -B scripts\script_eval.py ket-qua\checks.py ket-qua\audit_log_r1.csv --snapshots ket-qua\snapshots --schedule ket-qua\schedule.csv --data-vf Data-VF --round 1 --flags-out local\script_eval_r1_flags.csv --out local\script_eval_r1.json
```

## Đo vòng 2 (hậu kiểm)

Căn cứ `ngay-24/lab-24.md`, mục T4–T6: đánh giá trên snapshot `_T` và `_K1` của mọi phần việc, dùng `schedule_r2.csv`, không dùng `_K2`; các cờ không khớp phải được xem lại trước khi phân loại. Hướng dẫn cổng T6 tại `docs/lab-day24.html`, mục **T6 · Dây chuyền vòng 2 với script làm cổng QC**, yêu cầu chạy `checks.py` trước khi chuyền, sửa cờ hoặc ghi lý do giữ lại.

Đã chạy `script_eval.py --round 2` trên đủ 8 snapshot T/K1 hiện có. Đây là phép đo hậu kiểm sau khi các tệp đã được chuẩn bị; riêng kết quả tổng hợp không chứng minh `checks.py` đã chạy trước từng lần chuyền.

| Mã lỗi | Audit đối chiếu được | Cờ | Khớp audit | Recall | Precision tối thiểu |
| --- | ---: | ---: | ---: | ---: | ---: |
| E1 | 0 | 6 | 0 | `null` (không có audit E1) | `0/6 = 0,000` |
| E2 | 5 | 10 | 4 | `4/5 = 0,800` | `4/10 = 0,400` |
| E3 | 6 | 0 | 0 | `0/6 = 0,000` | `null` (không có cờ) |

- **Tổng:** `4/11 = 0,364` recall; `4/16 = 0,250` precision tối thiểu. Không có audit ngoài mẫu.
- Theo luật: `R_DAY` có `10` cờ, `4` khớp (`4/10=0,400`); `R_YAW` có `6` cờ, không cờ nào khớp audit (`0/6=0,000`). Chưa gọi các cờ không khớp là cờ nhầm.
- Bốn khớp E2 là L3, IDs `7227`, `7231`, `7252`, `7255`. Đã sửa tọa độ z trong `r2_L3_K1.csv` để đáy hộp trùng ước lượng mặt đường; ở `r2_L3_K2.csv`, Minh đã trả bốn hộp về đáy bản T, nên bốn khớp này chờ Huy xác nhận lại.
- Cờ L3 `s03f23`, ID `7165`, E1/R_YAW còn lại sau kiểm `r2_L3_K1.csv` và `r2_L3_K2.csv`. Rà soát BEV/Side và điểm thưa, bị che khuất chưa đủ chứng cứ về đầu/đuôi nên giữ nguyên, chờ thành viên/coach phân xử. Các cờ R2 chưa khớp còn lại cũng chưa được phân loại là cờ nhầm.

Kết quả máy được lưu ngoài hồ sơ nộp tại `local/script_eval_r2.json` và `local/script_eval_r2_flags.csv`; có thể tái tạo bằng:

```powershell
.\.venv\Scripts\python.exe -X utf8 -B scripts\script_eval.py ket-qua\checks.py ket-qua\audit_log_r2.csv --snapshots ket-qua\snapshots --schedule ket-qua\schedule_r2.csv --data-vf Data-VF --round 2 --flags-out local\script_eval_r2_flags.csv --out local\script_eval_r2.json
```
