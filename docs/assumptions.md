# Sổ giả định và rủi ro

| Giả định tính toán | Áp dụng và giới hạn |
| --- | --- |
| Răng thẳng, đồng tâm, module chung, không dịch chỉnh | Giải được bán kính và động học danh nghĩa. Kiểm tra profile, giao thoa, contact ratio và dung sai cần mô hình chi tiết. |
| Addendum 1m, dedendum 1,25m | Offset hướng ra ngoài cho đỉnh bánh ngoài và hướng vào trong cho đỉnh Ring. Giá trị dùng để khảo sát. |
| Planet phân bố đều | Kiểm tra đồng dư số răng và dây cung kề. Bao đỉnh là phép kiểm tra bảo thủ, có thể loại cấu hình mà biên dạng cụ thể chưa được phân tích. Biên chạm gồm dung sai số tương đối 10⁻¹². |
| Các tầng giống nhau | Ước tính nối tiếp dùng tích các tỷ số và hiệu suất. Animation mô tả tầng đầu. |
| Điểm vận hành ổn định, truyền công suất từ motor tới tải | Hiệu suất chỉ là tham số. Phép nhân mômen tại 0 rpm là hệ số danh nghĩa và không xác định mômen giữ. Chưa lập mô hình tổn thất, gia tốc, đảo truyền công suất hay phân tải. |

Giới hạn số giữ miền demo và khả năng vẽ trong browser. Số răng 1–10.000, số Planet 1–100, số tầng 1–12, module 10⁻⁶–10⁴ mm, tốc độ từ −10⁹ đến 10⁹ rpm và mômen vào từ 0 đến 10⁹ N·m. Miền toán dùng góc áp lực trong khoảng mở (0°, 90°) và hiệu suất trong (0, 1]. Những biên này thuộc phần mềm. Các góc rất gần 90° tạo đường thân khai có nhiều vòng trên một đoạn lấy mẫu hữu hạn.

## Đầu vào cần xác nhận trước khi chọn phần cứng

| Cần biết | Phân tích liên quan |
| --- | --- |
| Payload, tầm với, bậc tự do, CoM, khối lượng link và actuator | Lập worksheet cho từng khớp, kể tải trọng lực với tay nằm ngang, mômen quán tính, gia tốc, ma sát và biên làm việc. |
| Dải tốc độ, chu kỳ tải, độ chính xác, repeatability, độ rơ | Suy ra yêu cầu mômen liên tục/đỉnh và tốc độ ở động cơ. Xem torque–speed curve tại điều kiện driver và nguồn dự kiến. |
| Không gian lắp, phương án đỡ tải hướng kính và mômen lật | Chọn bố trí ổ đỡ, trục, pin, carrier, fastener và housing sau khi có load case. |
| Vật liệu, cấu hình in, buộc giữ khe hở, mòn và nhiệt | Coupon theo hướng lớp in, sau đó kiểm tra fit và tuổi thọ prototype. |
| Nguồn, dòng pha/stall, giới hạn nhiệt và giữ tải trọng lực | Chọn driver, nguồn, bảo vệ, tản nhiệt và phương án dừng/giữ tải theo phần cứng thực tế. Tải có thể rơi khi cắt nguồn. |

NEMA 17 là nhóm kích thước ứng viên. So sánh stepper, DC + encoder, BLDC + encoder và hobby servo theo torque–speed, dòng, nhiệt, khối lượng, độ rơ, tiếng ồn, khả năng backdrive, chi phí, điều khiển và bảo trì. ESP32 và magnetic encoder là hướng có thể thay đổi. Công cụ CAD, máy in, slicer và vật liệu ứng viên của bản mẫu được ghi trong [quy trình in](mechanics/printing.md). Chưa ấn định model linh kiện actuator, ngân sách, kích thước tích hợp, nguồn hoặc định mức tải.
