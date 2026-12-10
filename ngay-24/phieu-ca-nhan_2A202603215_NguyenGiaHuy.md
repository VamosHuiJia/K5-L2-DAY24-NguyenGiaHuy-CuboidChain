# Phiếu tự kiểm cá nhân · Day 24

Đọc [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html). Tự trả lời rồi mới mở gợi ý. Có thể ghi trên giấy hoặc lưu phiếu PDF trực tiếp từ bài bằng ảnh.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Em nhận ra hộp xe đen đang quay ngược đầu (E1); mũi tên cần chỉ về đầu xe. | Xe đen lộ cụm đèn hậu màu đỏ; sơ đồ đặt mũi tên về phía đuôi. | Xoay yaw 180°; giữ tâm và kích thước nếu hộp đã ôm đúng thân xe. Đối chiếu thêm ảnh đầu xe để xác nhận hướng. |
| Sơ đồ · Đáy hộp | Hạ cả hộp để đáy chạm mặt đường (E2), không kéo riêng cạnh đáy. | Hình nhìn ngang có khe hở dưới đáy; chiều cao hộp ban đầu đúng. | Giữ nguyên chiều cao, hạ tâm hộp đến khi đáy trùng mặt đường; kiểm theo điểm bánh xe và cụm LiDAR. |
| Sơ đồ · Kích thước và tâm | Hộp giữa quá nhỏ (E3), cần nới theo thân xe; hộp bên phải lệch tâm (E7), cần dời nguyên hộp về tâm xe. | Hộp giữa cắt vào hai đầu xe; hộp bên phải đủ kích thước nhưng bị dịch khỏi thân xe. | Xem thêm góc bên/trước hoặc cụm điểm LiDAR để kiểm phần bị che, không nới hộp theo suy đoán. |
| Ảnh Hội An | Em chọn nhãn Pedestrian cho người áo tím đang dắt xe. | Người này đi cạnh xe, một chân đặt trên mặt đường và tay giữ ghi-đông; không ngồi đạp xe. | Nếu cần xem thêm, em chọn ảnh ngang thấy toàn thân để kiểm tư thế và chân có đang đạp xe hay không. |
| Lô A | Giao lô (Release). | 3/60 lỗi chính = 5%; đã đủ hạn ngạch, quét đủ frame, không có lỗi nặng, E5 hay ca chờ. | Ghi lại kết quả quét và quyết định Release. |
| Lô B | Sửa và kiểm lại (Rework). | Đã xác minh người đi bộ chưa có hộp ở 22 m; đây là E5 nặng trong phạm vi ≤30 m. | Bổ sung hộp cho người bị bỏ sót, kiểm lại các frame liên quan rồi chạy QC lại. |
| Lô C | Chờ kiểm (Hold). | Có vật nghi bị bỏ sót nhưng ảnh hiện tại chưa đủ xác minh; chưa có căn cứ Rework khác. | Ghi frame và vị trí nghi thiếu, kiểm thêm camera hoặc cụm điểm LiDAR để xác định vật có thuộc phạm vi ≤50 m và chưa có hộp hay không; sau đó mới quyết định. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Em sẽ hạ cả hộp khi sửa lỗi đáy, không kéo riêng cạnh đáy để tránh làm sai chiều cao. Với vật bị che, em vẫn cần xem thêm camera hoặc điểm LiDAR trước khi kết luận kích thước hay có vật bị bỏ sót.
