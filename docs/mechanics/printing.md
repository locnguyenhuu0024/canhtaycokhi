# Công cụ thiết kế và in 3D

| Hạng mục | Thiết lập dự án |
| --- | --- |
| Thiết kế 3D | SolidCraft 0.58.0 Windows x64 portable tại `D:\solidcraft-0.58.0-windows-x64-portable`. Thao tác CAD qua SolidCraft MCP. |
| Máy in | Creality SparkX i7 |
| Filament | PETG hoặc PLA. Chọn một cuộn để chạy coupon và bộ mẫu cùng điều kiện. |
| Slicer | Creality Print, chọn profile SparkX i7 theo máy và đầu phun đang lắp. |

Creality công bố SparkX i7 hỗ trợ PLA và PETG. [Thông số SparkX i7 của Creality](https://www.creality.com/products/sparkx-i7)

## Thao tác SolidCraft qua MCP

1. Mở `solidcraft.exe` từ thư mục portable nếu cần xem thao tác trực tiếp trên desktop. MCP cũng có phiên headless. Xác nhận phiên và tệp đích bằng `inspect_design` trước khi chỉnh.
2. Tạo hoặc chỉnh chi tiết qua các lệnh SolidCraft MCP. Đo lại kích thước và thể tích, kiểm tra giao thoa nếu sửa bản lắp, rồi lưu tệp `.sc` và xuất STEP hoặc STL tương ứng qua MCP.
3. [Script Rev A](../../mechanical/cad/joint-01/build.py) ghi lại cách dựng và kiểm tra bản mẫu ban đầu qua CLI để có thể tái lập kết quả đã bàn giao.

## Chuẩn bị khớp 01

1. Nhập [coupon STL](../../mechanical/cad/joint-01/fit-coupon.stl) vào Creality Print. Các STL xuất theo mm, với mặt in tại $z=0$. Giữ chiều đứng của lỗ như trong CAD để so sánh coupon với chi tiết.
2. Xem từng lớp quanh lỗ và vành răng trong slicer. Dùng cùng profile, hướng in, vật liệu và hiệu chỉnh chân voi cho coupon và bộ mẫu.
3. Ghi đường kính thực của bạc và trục, kích thước lỗ đã in và mức fit khi quay tay. Ba hàng coupon theo mặt bằng CAD lần lượt ở $y=-21$, $-8$ và $11$ mm. Từ trái qua phải ở mỗi hàng, lỗ tăng 0,15 mm. Hàng lỗ đường kính nhỏ dành cho cổ bạc Planet, hàng giữa dành cho trục vào và hàng lớn dành cho trục ra.
4. Nếu cần đổi fit, dùng SolidCraft MCP để sửa `journal_clearance` của nắp hoặc `bore_diameter` của Planet qua `gear.edit`. Sau đó xuất STL tương ứng và kiểm tra lại. Đo cả răng mẫu trước khi chốt độ rơ.

| Hàng coupon | Đường kính CAD (mm), tăng dần |
| --- | --- |
| Bạc Planet Ø5 | 5,20 · 5,35 · 5,50 |
| Trục vào Ø12 | 12,30 · 12,45 · 12,60 |
| Trục ra Ø16 | 16,30 · 16,45 · 16,60 |
