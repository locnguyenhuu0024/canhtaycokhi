# Phương pháp nghiên cứu

1. Viết câu hỏi và tiêu chí quyết định. Ví dụ, đo tỷ số đầu ra để đối chiếu dự đoán; xác định mức sai lệch cho phép theo độ phân giải của phép đo trước khi đo.
2. Suy diễn quy luật từ các giả định, kiểm tra thứ nguyên, giới hạn và bất biến. Tách mô hình lý tưởng, dự đoán số, giả thuyết cần thử và kết quả đo.
3. Khóa baseline và thay đổi từng biến. Lưu phiên bản source, cấu hình cơ khí/firmware, mã thí nghiệm, điều kiện, đơn vị, thời điểm, sampling rate, hiệu chuẩn và sai số dụng cụ.
4. Ghi raw data nguyên trạng. Tách kết quả đã xử lý và dữ liệu mô phỏng. Báo cáo số lần lặp, số liệu thiếu, phương pháp xử lý và độ không đảm bảo. Liên kết kết quả về protocol và raw data.
5. So sánh dự đoán với quan sát, nêu sai khác và điều kiện hiệu lực. Lập ADR khi kết luận làm thay đổi thiết kế hoặc quy trình.

| Phép đo dự kiến | Dữ liệu và phân tích |
| --- | --- |
| Ratio | Dùng số vòng/dịch chuyển góc input và output, lặp hai chiều, đánh giá sai số so với tỷ số mô hình. |
| Backlash | Đổi chiều với tải nhỏ xác định, đo vùng chết ở đầu ra và ghi phương pháp tạo tải. |
| Accuracy và repeatability | Dùng góc đo độc lập, báo MAE/RMSE và độ phân tán theo hướng tiếp cận. |
| Torque và efficiency | Đo lực với tay đòn hoặc torque sensor và đo tốc độ hai phía ở trạng thái ổn định. Hiệu suất cơ khí là P cơ output chia P cơ input. Nếu mẫu số là công suất điện, ghi rõ phạm vi toàn hệ. |
| Nhiệt và độ bền | Ghi nhiệt độ, dòng, thời gian và load cycle. Chọn ngưỡng dừng từ cấu hình đã được đánh giá. |

Protocol tỷ số đầu tiên có trong [bài học](mathematics/planetary-kinematics.md). P1 hiện có dữ liệu tính toán; những phép đo trên là công việc dự kiến.
