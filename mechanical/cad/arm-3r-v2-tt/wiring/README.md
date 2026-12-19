# RAM-R01 V2 · Khay điều khiển và dây dẫn

Mở [bản lắp](V2-Wiring.sc) để xem toàn bộ tay máy. Xoay sang phía động cơ vàng để nhìn dây lên vai và khuỷu. Mở [khay](TT48-HS2459V.sc) để chỉnh từng đường spline trong SolidCraft. [Sơ đồ tương tác](wiring.html) cho phép lọc riêng theo khớp. Thư mục chứa bản sao các thành phần cơ khí để giữ nguyên V2 gốc.

**Đây là bản bố trí tĩnh ở ba góc 0°.** Hai đầu dây nguồn kết thúc ngoài khay, biểu thị dây đi tới adapter và USB. Khay mở 158 × 140 mm đặt cạnh đế. Đỡ bo bằng các khối minh họa, chưa có lỗ bắt vít hay kẹp giữ. Bo NodeMCU lấy bao giả định 55 × 28 mm. Hai [DRV8833 Hshop HS2459V](https://hshop.vn/mach-dieu-khien-dong-co-drv8833-dc-motor-driver) lấy kích thước 18 × 21 mm. Hình học cọc chân và thứ tự hai hàng là quy ước để đọc dây. Kiểm tra chữ in trên bo thật trước khi nối. Không dùng sơ đồ Pololu cũ để suy ra chân STBY.

| Cụm | Vào từ NodeMCU | Ra động cơ | Màu cặp dây ra |
|---|---|---|---|
| Bo 1 A · đế | D1 → AIN1, D2 → AIN2 | A01, A02 | Cam, trắng |
| Bo 1 B · vai | D5 → BIN1, D6 → BIN2 | B01, B02 | Tím, trắng |
| Bo 2 A · khuỷu | D7 → AIN1, D8 → AIN2 | A01, A02 | Xanh ngọc, trắng |
| Bo 2 B · dự phòng | BIN1, BIN2 kéo GND | B01, B02 hở | Không có |

Jack 5 V DC → cầu chì → công tắc → cầu chia → VM hai bo. Dây đen chung GND, gồm cả GND NodeMCU. NodeMCU dùng USB riêng, không ghép hai cực dương nguồn. Mỗi tụ 470 µF đấu dương vào VM và âm vào GND. Hai đường xanh lá từ 3V3 tới STBY giả định bo nối thẳng tới nSLEEP của [DRV8833](https://www.ti.com/lit/ds/symlink/drv8833.pdf). Cần xác minh mạch kéo trước khi nối. NC để hở. 5 V / 5 A là dự toán cho thử nghiệm, chưa xác định dòng kẹt động cơ.

Các mối tiếp xúc ở chân là chủ ý hình học. Dây đi theo đường tâm minh họa, chưa tính chiều dài cắt, chỗ neo, độ chùng, bán kính uốn, cuốn dây khi đế xoay hay khoảng quét toàn hành trình. Chưa dựng đầu cos, mối hàn và tụ gốm 100 nF trên từng động cơ. Không chạy thử cả tay với cách đi dây tĩnh này. Cần đo bo, kiểm tra nguồn, cố định bó dây và thử từng động cơ rời trước.

