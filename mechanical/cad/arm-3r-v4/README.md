# RAM-R01 Flex V4 · Khép khe hở quanh hộp số

Mở [bản TT](Flex4-TT.sc) hoặc [bản bước](Flex4-N17.sc) trong SolidCraft cùng các tệp nguồn .sc. [STEP TT](Flex4-TT.step) và [STEP NEMA](Flex4-N17.step) là bản tĩnh. [Cụm hai tầng](V4-Pair.sc) cho phép ẩn vỏ khi xem bánh răng. V3 được giữ riêng.

## Mặt cắt dọc trục

Lấy mặt ngoài nắp vào làm \(z=0\), chiều dương từ động cơ tới tay đòn. Đơn vị mm. Kích thước 52 mm chỉ tính vỏ cụm hai tầng, không tính trục nhô, gá, động cơ hoặc mạch.

| Vùng theo trục | Chi tiết |
|---|---|
| 0–11 | InShell, nắp dày 5 và thành bao đĩa vào |
| 11–20 | Ring và cụm răng tầng một |
| 20–32 | Divider bao đĩa ra tầng một và đĩa vào tầng hai |
| 32–41 | Ring và cụm răng tầng hai |
| 41–52 | OutShell và đĩa ra cuối |

V3 dài \(31+30+31=92\) mm. V4 dài \(11+9+12+9+11=52\) mm, giảm 40 mm ở mỗi khớp vai và khuỷu. Bộ đế vẫn một tầng 31 mm. Đường kính thân 112,125 mm, mặt gá Ø118. Giữ tỷ số danh nghĩa \(i=(1+72/18)^2=25\) khi khóa cả hai Ring, riêng đế \(i=5\).

[DirectSun](V4-DirectSun.sc) là một khối gồm đĩa ra tầng một, cổ Ø17 và Sun tầng hai. Bỏ ống nối Relay, vòng Bridge và hai nắp trung gian. Khoảng cách mặt đĩa với răng liền kề là 0,5 mm, hai đĩa ở giữa cách nhau 1 mm. Mặt bích quay cách nắp cuối 1 mm. Không ép các mặt quay chạm nhau. Thành ngoài không còn các khe hở quanh đĩa nhưng không có phớt hoặc chứng nhận chống nước, bụi.

## Gá, mạch và dây

Hub4 ở vai và khuỷu, BaseHub4 ở đế thay trụ rời bằng vành bao rỗng. Đổi cả tấm và khớp nối theo loại motor. Lỗ gá M3 cách nhau 50 × 50 mm, ba lỗ M4 trên vòng chia Ø105,5. Giữ 180 mm từ vai tới khuỷu và 150 mm từ khuỷu tới bích. Dời điểm đỡ vai về phía động cơ để loại bỏ tấm đỡ ở giữa hai tầng. Cẳng tay dịch 20 mm theo chiều trục ra so với V3, cần tính lại tải lệch tâm. Không lắp lẫn bộ vỏ V3 với DirectSun.

Hai NodeMCU vẫn ở đế và vai. Bản TT dùng hai DRV8833, kênh A của bo đế cho J1, A và B của bo vai cho J2 và J3. Bản NEMA dùng ba A4988. Đường dây mới thể hiện tư thế gốc, không biến dạng khi Drive Joint. Xem [giao diện điện và giới hạn V3](../arm-3r-v3/README.md) cho các giả định về nguồn và driver.

## Kiểm tra và bước còn lại

[Hình nhìn ngang](profile.png) và [góc xiên](front.png) từ bản TT. Hai bản kiểm tra tại \((J1,J2,J3)\) bằng \((0,0,0)\), \((0,-60,75)\) và \((-35,15,-35)\) độ. Quy tắc bàn tay phải, J1 quanh +Z, J2 và J3 quanh −Y cục bộ. Ở mốc 0°, tay trên nghiêng 60° và cẳng tay nghiêng −15°. Các khối bên trong từng hộp số được cố định trong kiểm tra tư thế. Chưa mô phỏng chu kỳ ăn khớp hay quét liên tục.

Cần thử lắp riêng DirectSun, kiểm tra khe dọc trục, độ đảo, khả năng lắp đai ốc M3 và tiếp cận vít hãm trước khi đóng vỏ. Cần chọn lại chiều dài thanh ren M4 theo cụm mới. Chưa có đủ ổ chịu tải, khóa trục cuối, cơ cấu chống rơi và dẫn dây động. Chưa xác nhận khả năng in, lắp thật, nhiệt độ hoặc tải.

