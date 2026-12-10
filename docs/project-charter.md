# Project charter

RAM-R01 là phòng nghiên cứu cá nhân về robotics và applied mathematics. Mục tiêu là xây dựng năng lực tự suy diễn, mô phỏng, thiết kế, chế tạo và đo kiểm một cụm truyền động khớp trước khi tích hợp vào cánh tay robot.

## Phạm vi khởi đầu

- P0 thiết lập quy ước làm việc, phương pháp nghiên cứu, chương trình học, giả định và tiêu chí nghiệm thu.
- P1 kiểm chứng mô hình động học và hiệu suất danh nghĩa của bộ hành tinh răng thẳng, chung module, không dịch chỉnh. Sun là đầu vào, Ring đứng yên, Carrier là đầu ra.
- Mục tiêu dài hạn gồm CAD tham số, bench test, actuator vòng kín và robot 2R. Kết quả hiện tại là phép tính mô hình. Việc chọn motor và làm CAD chịu tải cần các đầu vào và quyết định nêu trong [sổ giả định](assumptions.md).

## Quy ước

Tính góc bằng radian và vận tốc góc bằng rad/s trong engine. Giao diện nhập góc áp lực bằng độ, tốc độ bằng rpm và kích thước hộp số bằng mm. Dùng N·m cho mômen và W cho công suất. Khi tính tải khớp, dùng khối lượng kg, chiều dài m và gia tốc m/s². Chiều dương ngược chiều kim đồng hồ nhìn theo phía đã chọn của trục. Trong vòng truyền tiến, rpm mang dấu còn mômen và công suất được báo theo độ lớn.

Tiêu chí thành công từng bước nằm trong [roadmap](../ROADMAP.md). Dữ liệu thực nghiệm phải truy về phép đo, cấu hình và hiệu chuẩn tương ứng.
