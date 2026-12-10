# ADR 0001 · Một engine Python cho notebook và Gearbox Lab

**Trạng thái** Đã áp dụng cho P1.

## Bối cảnh

Cần tái lập công thức độc lập với UI và chạy simulator trên máy cá nhân. Repo khởi đầu trống. Máy có Python và Node. Dòng dữ liệu mô phỏng cần định danh rõ để bảo toàn nguồn gốc.

## Quyết định

- `gearbox/model.py` chứa kiểu dữ liệu bất biến và các hàm thuần cho hình học, Willis, công suất và đường thân khai.
- `gearbox/lab.py` chuyển đổi đầu vào độ sang radian, chuẩn hóa JSON phiên bản 1 và dùng kết quả trực tiếp từ engine. JSON lưu đường kính gián tiếp qua các bán kính có tên đơn vị, và dữ liệu đường thân khai là cặp tọa độ mm.
- `gearbox/server.py` phục vụ tệp giao diện, mẫu tại `GET /api/example` và phép tính tại `POST /api/analyze` qua loopback. Geometry không đạt trả kết quả chẩn đoán và `performance: null`. Đầu vào ngoài miền hợp lệ trả HTTP 422.
- `apps/gearbox-lab/` dùng HTML/CSS/JavaScript và Canvas. Browser tích phân góc bằng vận tốc engine cung cấp với hệ số thời gian chung, giữ nguyên quan hệ động học. Dấu góc và vòng chia mô tả chuyển động.
- Notebook và test gọi engine trực tiếp. P1 chỉ dùng thư viện chuẩn Python ở runtime.

## Phương án đã cân nhắc

Web tĩnh với engine JavaScript giảm yêu cầu khởi động Python, đổi lại cần đồng bộ hai triển khai và bộ vector chung. React hoặc đóng gói ứng dụng desktop hữu ích khi giao diện phức tạp hơn, nhưng thêm công cụ build hoặc đóng gói. Cách hiện tại cần giữ một tiến trình Python và có thể đổi frontend khi phạm vi mở rộng.

## Hướng kiến trúc sau P1

Dashboard/Python host → ESP32 → driver → motor → gearbox → khớp. Encoder output đưa góc đo về MCU. Tại P4–P5, xác định giao thức version/command ID/ACK và tách HAL, driver, encoder, control loop, telemetry, safety supervisor. State machine dự kiến DISABLED, IDLE, HOMING/CALIBRATING, READY, MOVING, FAULT và E_STOP. Mọi mô hình firmware và hardware mode sẽ cần gate tương ứng.
