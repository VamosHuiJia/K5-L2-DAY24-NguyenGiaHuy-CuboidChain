# Phiếu tự kiểm cá nhân · Day 24

- **Họ và tên:** Nguyễn Quốc Khánh · **MSSV:** `2A202603238` · **Nhóm:** `N15`

Đọc [bài bằng ảnh](../docs/lab/nhap-mon-day-24.html). Tự trả lời rồi mới mở gợi ý. Có thể ghi trên giấy hoặc lưu phiếu PDF trực tiếp từ bài bằng ảnh.

| Ca | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Việc cần kiểm thêm hoặc hành động kế tiếp |
| --- | --- | --- | --- |
| Ảnh bãi xe · Hướng đầu | Em xác định hộp sai đang quay ngược đầu (`E1`, lệch 180°); cần xoay mũi tên `+X` về phía đầu xe. | Em thấy cụm đèn hậu đỏ nằm ở phía mũi tên đang chỉ, tức mũi tên đang quay về đuôi xe. | Chuyển sang góc nhìn `Top`, giữ chấm xanh ngoài hộp xoay `yaw` 180°, giữ nguyên tâm và kích thước nếu hộp đã ôm khớp thân xe rồi đối chiếu lại camera. |
| Sơ đồ · Đáy hộp | Em chọn hạ nguyên cả hộp xuống cho đáy chạm mặt đường (`E2`), không kéo riêng cạnh đáy. | Ở góc nhìn `Side`, em thấy có khoảng hở rõ dưới đáy hộp trong khi chiều cao thân hộp vẫn đúng. | Nhấn giữ trong lòng hộp (tránh các chấm đỏ ở góc) và kéo thẳng xuống tới hàng điểm nền để giữ nguyên chiều cao `h` và mép nóc. |
| Sơ đồ · Kích thước và tâm | Em xác định khung giữa bị co nhỏ (`E3`) cần nới cạnh; khung phải giữ đúng kích thước nhưng lệch tâm (`E7`) cần dời cả hộp. | Em thấy khung giữa cắt vào hai đầu thân xe dù tâm đặt đúng; khung phải đủ kích thước nhưng dịch lệch khỏi cụm điểm xe. | Đối chiếu góc `Front`/`Side` và cụm điểm LiDAR ở phần bị che để nới đúng mép cắt thiếu hoặc dời nguyên hộp về đúng tâm cụm điểm. |
| Ảnh Hội An | Em chọn gán nhãn `Pedestrian` cho người áo tím đang dắt xe đạp. | Em thấy người này đứng/đi bên cạnh xe đạp, bàn chân chạm mặt đường và tay cầm ghi-đông, không ngồi trên yên đạp xe. | Nếu bị khuất tầm nhìn, em sẽ kiểm tra thêm ảnh góc nhìn ngang toàn thân để chắc chắn tư thế không đang cưỡi/đạp xe. |
| Lô A | Em quyết định **Release** (Giao lô). | Em thấy chỉ có `3/60` lỗi chính (`= 5%`, chưa vượt ngưỡng `> 5%`), đã đủ hạn ngạch mẫu, quét đủ frame và không có lỗi nặng, `E5` hay ca chờ phân xử. | Lưu biên bản kiểm tra và ký quyết định **Release**. |
| Lô B | Em quyết định **Rework** (Sửa và kiểm lại). | Em thấy đã xác minh có `Pedestrian` bị bỏ sót hộp ở khoảng cách `22 m` — đây là lỗi `E5` nặng trong phạm vi `≤ 30 m`. | Bổ sung cuboid cho vật thiếu, rà lại các frame lân cận rồi thực hiện kiểm lại toàn bộ lô trước khi xét giao. |
| Lô C | Em quyết định **Hold** (Chờ kiểm thêm). | Em thấy có ca nghi thiếu vật nhưng ảnh hiện tại chưa đủ bằng chứng xác minh vật có nằm trong `≤ 50 m` và chưa có hộp hay không; chưa có lỗi nặng để Rework. | Ghi nhận frame và vị trí nghi vấn vào ca chờ phân xử, kiểm tra bổ sung ảnh camera/cụm điểm LiDAR rồi mới chốt **Release** hoặc **Rework**. |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: Khi sửa lỗi đáy `E2`, em sẽ hạ hoặc nâng nguyên cả hộp (hoặc kiểm đồng thời cả mép nóc) thay vì kéo riêng một cạnh làm thay đổi chiều cao `h` gây lỗi `E3`; với các ca nghi bị che hoặc thiếu vật, em vẫn cần đối chiếu thêm ảnh camera và cụm điểm LiDAR trước khi kết luận.
