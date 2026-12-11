# Phiếu tự kiểm cá nhân · Day 24 · Mai Quang Khải (`2A202603204`)

Đọc [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html). Tự trả lời rồi mới mở gợi ý.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Hộp bị quay ngược đầu (`E1` nặng); cần xoay mũi tên về phía đầu xe. | Cụm đèn hậu đỏ ở đuôi xe đen hướng ra phía ngoài, nhưng mũi tên đầu hộp lại chỉ vào cụm đèn hậu. | Giữ nguyên tâm và kích thước nếu đã khớp thân xe, xoay yaw `180°` ở góc nhìn Top rồi kiểm lại bằng ảnh camera. |
| Sơ đồ · Đáy hộp | Hạ cả hộp xuống cho đáy chạm mặt đường (`E2`), không kéo riêng cạnh đáy. | Góc nhìn Side cho thấy khoảng hở rõ rệt giữa đáy hộp và vạch mặt đường trong khi chiều cao hộp đã đúng. | Kéo trong lòng hộp ở góc Side/Front để hạ nguyên khung xuống sát hàng điểm mặt đất, giữ nguyên `h` và `rx = ry = 0`. |
| Sơ đồ · Kích thước và tâm | Hộp giữa bị thiếu kích thước (`E3`) cần nới cạnh; hộp phải bị lệch tâm (`E7`) cần dời nguyên hộp. | Hộp giữa tâm đúng nhưng các cạnh cắt vào phần thân xe đen; hộp phải giữ đúng kích thước nhưng trượt lệch khỏi thân xe. | Nới các cạnh bị cắt ở hộp giữa và dời nguyên khung hộp phải về tâm xe; đối chiếu thêm góc Side/Top và cụm điểm LiDAR cho phần bị xe xanh che. |
| Ảnh Hội An | Gán nhãn `Pedestrian` cho người áo tím. | Người áo tím đứng cạnh xe đạp, chân đặt trên mặt đường và tay giữ ghi-đông (dắt xe, không ngồi trên yên đạp). | Nếu cần xác nhận chắc chắn hơn, mở thêm góc ảnh ngang toàn thân để kiểm tra rõ hai chân không đặt lên bàn đạp. |
| Lô A | **Release** (Giao lô). | Đủ hạn ngạch `60` hộp, `3/60` lỗi chính (`= 5%`, đúng ngưỡng), không có lỗi nặng, đã quét đủ frame và không có `E5` hay ca chờ. | Ghi biên bản nghiệm thu `Release` kèm số liệu mẫu và danh sách frame đã quét. |
| Lô B | **Rework** (Sửa và kiểm lại). | Lượt quét frame xác minh một người đi bộ ở `22 m` chưa có hộp — đây là lỗi `E5` mức nặng (`≤ 30 m`). | Bổ sung hộp còn thiếu, rà soát lại các frame lân cận và thực hiện QC 5 lại sau khi sửa. |
| Lô C | **Hold** (Chờ kiểm). | Có vật nghi bị bỏ sót (`E5`) nhưng ảnh hiện tại chưa đủ bằng chứng xác minh, chưa đủ căn cứ để kết luận `Rework`. | Ghi rõ frame, vị trí nghi thiếu và mở thêm các góc camera/point cloud LiDAR để xác nhận vật có nằm trong `≤ 50 m` và đủ điều kiện gán nhãn hay không. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Khi sửa lỗi đáy `E2` ở góc Side, ngoài việc hạ/nâng nguyên hộp để giữ đúng chiều cao, cần kiểm tra đồng thời mép nóc để không cắt mất điểm nóc xe; với các ca bị che khuất một phần như xe đen hoặc người dắt xe, cần đối chiếu nhiều góc camera kết hợp point cloud trước khi chốt kích thước hoặc phân loại.
