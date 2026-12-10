# In thử khớp 01 với 28BYJ-48 5 V

[Bản lắp bộ gá bàn SolidCraft](../../mechanical/cad/joint-01/joint-01-28byj48-print-bench.sc) giữ trục khớp thẳng đứng. Motor ở trên, trục ra quay dưới nắp và cách bàn danh nghĩa 4,5 mm nhờ ba chân kê. Bộ gá độc lập với hai tay đòn của concept. Mục tiêu P3 là kiểm tra độ lắp và quay tay không tải. Thử cấp điện là bước P4 sau khi xác nhận quay tay.

[File 3MF gom sẵn](../../mechanical/cad/joint-01/print/RAM-R01-28BYJ48-SparkX-i7.3mf) chứa bộ gá bàn và phần bổ sung để lắp cả cánh tay. Bàn 1 chứa hai coupon. Bàn 2 chứa Ring, hai nắp và tấm gá motor. Bàn 3 chứa bánh răng, Carrier, khớp nối, cữ và chân kê. Bàn 4 đến 6 lần lượt chứa đế, tay dưới với ba cữ 16 mm, và tay trên. Tổng cộng 25 chi tiết. Chọn lại filament theo cuộn đang dùng trước khi slice.

## Danh sách STL và số lượng

| Nhóm | STL | Số lượng |
| --- | --- | ---: |
| Coupon bạc và trục | [fit-coupon](../../mechanical/cad/joint-01/fit-coupon.stl) | 1 |
| Coupon hai mặt vát trục motor | [dd-shaft-coupon](../../mechanical/cad/joint-01/print/28byj48-dd-shaft-coupon.stl) | 1 |
| Bánh răng | [sun](../../mechanical/cad/joint-01/sun.stl), [ring](../../mechanical/cad/joint-01/ring.stl) | 1 mỗi loại |
| Bánh hành tinh | [planet](../../mechanical/cad/joint-01/planet.stl) | 3 |
| Carrier | [input-carrier](../../mechanical/cad/joint-01/input-carrier.stl), [output-carrier](../../mechanical/cad/joint-01/output-carrier.stl) | 1 mỗi loại |
| Nắp | [input-cap](../../mechanical/cad/joint-01/input-cap.stl), [output-cap](../../mechanical/cad/joint-01/output-cap.stl) | 1 mỗi loại |
| Tấm gá motor | [motor-plate](../../mechanical/cad/joint-01/print/28byj48-motor-plate.stl) | 1 |
| Khớp nối chẻ Ø12 sang trục hai mặt vát | [input-coupling](../../mechanical/cad/joint-01/print/28byj48-input-coupling.stl) | 1 |
| Cữ 30 mm dưới tấm gá | [motor-post](../../mechanical/cad/joint-01/print/28byj48-motor-post.stl) | 3 |
| Chân kê 18 mm ở phía trục ra | [bench-foot](../../mechanical/cad/joint-01/print/28byj48-bench-foot.stl) | 3 |

## Thứ tự in và lắp

1. Trong Creality Print, chọn SparkX i7 và profile vật liệu đang có. In **hai coupon trước**, giữ cùng vật liệu và hướng in với chi tiết tương ứng. Với nozzle 0,4 mm, bắt đầu bằng profile lớp 0,20 mm. Coupon trục hai mặt vát có ba cặp đường kính bao/khoảng cách qua hai mặt vát là 5,15/3,10, 5,25/3,20 và 5,35/3,30 mm. Khớp nối dùng cặp giữa. Nếu cỡ giữa kẹt hoặc rơ, ghi lại cỡ fit trước khi in khớp nối. [Thông số SparkX i7](https://www.creality.com/support/sparkx-i7)
2. Import STL ở đơn vị mm, tỷ lệ 100%. Giữ mặt đặt bàn đã xuất. Xem preview lớp in tại hốc chẻ, lỗ vít ngang và hốc hai mặt vát của khớp nối. Giữ hốc lắp sạch và thử riêng hai đầu khớp nối trước khi kẹp lên trục motor.
3. Lắp Carrier bằng ba bạc trơn OD 5 mm, ID vừa M3, dài 10 mm, cùng ba vít M3 × 16 và đai ốc. Quay thử từng Planet. Xếp cả cụm theo thứ tự chân kê → nắp ra → Ring và cụm bánh răng → nắp vào → cữ 30 mm → tấm gá motor. Dùng ba vít M4 × 90, vòng đệm và đai ốc xuyên cả cụm. Kiểm tra chiều dài thực và để đầu vít chìm trong hốc chân kê.
4. Dùng hai vít M3 × 12 và đai ốc cho tai motor, thử cùng vòng đệm. Dùng vít M3 × 20 và đai ốc cho đầu kẹp chẻ của khớp nối. Các chiều dài vít là cỡ đề xuất, kiểm tra độ nhô và không gian cho đầu vít khi lắp. Căn motor sao cho trục quay tự do. Quay tay cả hai chiều khi chưa gắn motor, xác nhận 5 vòng Sun cho 1 vòng Carrier. Sau đó lắp motor và thử tách riêng nguồn 5 V cho driver theo [quy trình thử 28BYJ-48](arm-01-28byj48-bench.md).

## Lắp cùng hai tay đòn

[Bản lắp cánh tay để thử fit](../../mechanical/cad/joint-01/arm-01-print-fit.sc) dùng chung hộp số, tấm gá motor và khớp nối với bộ gá bàn. Thay cữ motor 30 mm bằng ba cữ 16 mm để nhường chỗ cho mặt bích tay dưới dày 14 mm. Chân kê 18 mm dùng khi đặt khớp trên bàn. Khi lắp lên cánh tay, đế có càng và hai lỗ xuyên để bắt tay dưới. Tay trên có đầu kẹp chẻ khóa vào cổ Carrier Ø16.

| Chi tiết bổ sung | STL | Số lượng |
| --- | --- | ---: |
| Đế bầu dục và càng gá | [arm-01-base](../../mechanical/cad/joint-01/print/arm-01-base.stl) | 1 |
| Tay dưới | [arm-01-lower-link](../../mechanical/cad/joint-01/print/arm-01-lower-link.stl) | 1 |
| Tay trên và đầu kẹp | [arm-01-upper-link](../../mechanical/cad/joint-01/print/arm-01-upper-link.stl) | 1 |
| Cữ ngắn cho mặt bích tay dưới | [arm-01-motor-spacer-16](../../mechanical/cad/joint-01/print/arm-01-motor-spacer-16.stl) | 3 |

Hai đoạn có khoảng cách tâm danh nghĩa 200 mm. Với cấu hình cánh tay, dự kiến dùng hai bộ vít M4 × 45 cho càng đế, ba bộ vít M4 × 75 hoặc × 80 cho cụm hộp số và tấm gá motor, cùng một bộ vít M3 × 30 cho đầu kẹp của tay trên. Đo chiều dài kẹp, độ nhô và mức ăn ren trước khi siết. Cụm motor trên cánh tay dùng tấm gá rời để tháo lắp từ phía sau.

Đã kiểm tra mesh và mặt đáy. Đây là bản in kiểm tra lắp ráp và quay tay có đỡ. Khi thử điện với 28BYJ-48, dùng bộ gá bàn hoặc đỡ tay trên để bỏ tải trọng lực quanh khuỷu. Chưa xác nhận kết quả slice, độ lắp vật lý hay khả năng chịu tải.
