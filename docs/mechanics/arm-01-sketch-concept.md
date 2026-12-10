# Cánh tay 01 · Bản lắp theo phác thảo

[Mở bản lắp SolidCraft](../../mechanical/cad/joint-01/arm-01-sketch-concept.sc). Bản concept giữ bố cục của phác thảo người dùng cung cấp gồm đế bầu dục, tay dưới nghiêng sang một phía, khớp tròn ở khuỷu và cẳng tay nghiêng về phía đối diện. Chọn một khớp chủ động ở khuỷu. Tay dưới cố định trên đế. Đầu trên có mặt gá tròn để lắp dụng cụ.

[Cấu hình thử không tải với 28BYJ-48 5 V](arm-01-28byj48-bench.md) có bản lắp riêng, mặt gá rời và khớp nối cho trục hai mặt vát.

[Bộ 3MF để in thử khớp và cả hai tay đòn](print-28byj48-bench.md) dùng bản lắp riêng có càng đế, tay trên kẹp lên trục Carrier và tấm gá motor tháo rời.

| Kích thước hoặc vị trí | Giá trị concept |
| --- | --- |
| Đế bầu dục | 190 × 148 mm, dày 18 mm |
| Từ chân tay dưới đến tâm khuỷu | 200 mm |
| Từ tâm khuỷu đến tâm mặt gá đầu tay | 200 mm |
| Đường kính vỏ khuỷu | 124 mm |
| Đường kính mặt gá đầu tay | 49 mm |
| Tư thế tham chiếu | Hai đoạn dài nghiêng 30° so với phương đứng về hai phía. |

Mặt chuyển động là XZ, Z hướng lên và trục khuỷu theo phương Y. Tâm chân tay dưới, khuỷu và mặt gá đầu tay lần lượt có tọa độ XZ là $(0,42)$, $(100,215{,}205)$ và $(0,388{,}410)$ mm. Tay dưới ở phía sau khớp, cẳng tay ở phía trước, hai phần ăn vào hai phía của cụm đồng trục.

Tay dưới giữ vỏ khuỷu và khoang motor. Motor truyền qua khớp nối tới Sun. Ring đứng yên trong vỏ, Carrier dẫn động trục cẳng tay qua ống nối. Hai ổ đỡ ở phía trước vỏ khuỷu đỡ trục ra. Mô hình bố trí vòng mã hóa ở phía quay và đầu đọc trên phần vỏ cố định. Motor, ổ đỡ, khớp nối và encoder dùng hình bao tham chiếu để dành chỗ lắp.

Tải 2 kg và mục tiêu định cỡ 10 N·m được giữ theo [worksheet khớp khuỷu](joint-01-actuator.md). Tâm mặt gá đầu tay cách khuỷu 200 mm. Khi có dụng cụ gắp, cần tính lại theo tâm tải thật. Bộ giảm tốc bên trong là Rev A 5:1 để xem bố trí. Hướng khảo sát 25:1 có thể làm đổi chiều dày và đường bao khuỷu. Trạng thái bản lắp là concept. Bước xác nhận cơ khí gồm hành trình và cữ chặn, mối lắp, kết cấu chịu tải, giữ tải khi mất điện và neo đế khi thử.
