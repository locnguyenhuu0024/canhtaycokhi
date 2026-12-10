# Cấu hình thử 28BYJ-48 5 V

[Bản lắp SolidCraft](../../mechanical/cad/joint-01/arm-01-28byj48-bench.sc) thay động cơ hình bao và khớp nối trong [concept cánh tay 01](arm-01-sketch-concept.md) bằng cấu hình cho 28BYJ-48 5 V. Mục tiêu là thử chiều quay và tỷ số truyền của cụm khuỷu trên bàn. Tải nâng 2 kg thuộc cấu hình actuator có tải.

[Danh sách STL và thứ tự in](print-28byj48-bench.md) dùng bộ gá bàn riêng, lắp được với hộp số Rev A mà không cần in hai tay đòn.

## Mặt gá và khớp nối

- Mặt gá rời dùng bốn lỗ của đĩa motor hiện có và bốn cữ cao 4 mm. Hai rãnh cho tai motor có tâm ngang cách nhau 35 mm theo bản vẽ tham chiếu. Trục Ø5 có hai mặt vát. Mô hình đặt tâm vỏ lệch 8 mm so với trục ra và chỉnh theo rãnh để trục ra đồng trục với Sun. [Bản vẽ tham chiếu Kiatronics](https://download.mikroe.com/documents/datasheets/step-motor-5v-28byj48-datasheet.pdf), [kích thước tham chiếu](https://www.theengineeringprojects.com/component/28byj-48/specifications).
- Khớp nối rời có hốc hai mặt phẳng ở phía 28BYJ-48 và đầu kẹp chẻ có chỗ cho vít M3 ở phía cổ Sun Ø12. Hốc CAD dùng bao Ø5,25 và khoảng cách hai mặt phẳng 3,20 mm để thử fit. Đo tâm tai, vị trí trục, chiều dài phần vát, khoảng cách hai mặt phẳng và đường kính trục trên motor thực trước khi chốt dung sai in.
- Motor, vít và chỗ thoát dây cần đối chiếu khi lắp thử. CAD thể hiện hình bao motor, mặt gá, cữ và khớp nối. Khoảng hở thực và khả năng kẹp chưa được đo.

## Mômen và cách thử

Datasheet nêu mômen kéo trên 34,3 mN·m ở 120 Hz tại trục ra tích hợp của motor. Lấy mốc đó để tính minh họa với hộp số Rev A 5:1 và hiệu suất giả định 75%, trục khuỷu cho khoảng $0{,}0343\times5\times0{,}75=0{,}129\ \mathrm{N\,m}$. Đây là ước lượng theo mốc datasheet. Cẳng tay và bộ gắp giả định 0,6 kg ở 100 mm đã tạo khoảng 0,589 N·m khi nằm ngang. Thử motor này với cụm khuỷu tháo tay đòn trên, hoặc với trục khuỷu đặt đứng và phần quay được đỡ, để loại mômen nâng do trọng lực quanh trục.

Sau khi mẫu cơ khí quay tay tự do, dùng nguồn 5 V cho driver ULN2003 và nối chung GND với vi điều khiển. Thử motor rời trước rồi lắp vào bộ giảm tốc. Đánh dấu hai trục và đo góc theo từng chiều. Với Ring đứng yên, 5 vòng đo tại trục Ø5 bên ngoài motor cho 1 vòng Carrier theo tỷ số hình học. Tỷ số truyền tích hợp 1:64 đã nằm bên trong motor. Số xung cho một vòng trục Ø5 được hiệu chỉnh trực tiếp ở chế độ kích đã chọn. [Ví dụ driver và nguồn 5 V](https://www.gentiam.com/wp-content/uploads/2022/09/GentiamElectronics-28BYJ-48-Stepper-Motor-Datasheet-Rev20220925-final.pdf#page=22).
