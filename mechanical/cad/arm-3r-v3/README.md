# RAM-R01 Flex · Điện tử phân tán trên ba khớp

Mở [Flex-TT-2D.sc](Flex-TT-2D.sc) hoặc [Flex-N17.sc](Flex-N17.sc) cùng các tệp .sc liên kết trong thư mục. [So sánh hai cụm](Joint-options.sc) đặt hai bộ truyền động cạnh nhau. Dùng [STEP TT](Flex-TT-2D.step) và [STEP NEMA](Flex-N17.step) để trao đổi hình học tĩnh. Đây là concept kiểm tra bố trí P2.

## Chỉ dùng hai NodeMCU

| Khớp | Điều khiển | Bản TT48 | Bản NEMA 17 |
|---|---|---|---|
| Đế J1 | NodeMCU 1 cục bộ, D1/D2 | DRV8833 số 1, A | A4988 số 1 |
| Vai J2 | NodeMCU 2 cục bộ, D1/D2 | DRV8833 số 2, A | A4988 số 2 |
| Khuỷu J3 | Tín hiệu từ NodeMCU 2, D5/D6 | DRV8833 số 2, B | A4988 số 3 |

Đế và vai mỗi nơi có một EdgeNode. Bản TT không có mạch ở khuỷu. Bản NEMA có một A4988 ở khuỷu. Mỗi bộ điện tử nằm phía vào của hộp số, trên gờ của HubFlex. Mạch đế đứng yên cùng thân đế. Mạch vai quay theo J1.  Hai bo NodeMCU là các hình bao giả định 55 × 28 mm. Đường anten, cổng và chân cắm chỉ để nhận diện. Chừa khoảng thoáng RF và kiểm tra truy cập USB trên mẫu thật.

### Đường dây

- TT-TwoLoom (TT) và FlexLoom (NEMA) gom dây thành bó để thấy đường đi. Base in biểu thị dây đi từ nguồn bên ngoài. Hai đoạn logic ngắn nối mỗi NodeMCU với driver cùng khớp. Tower feed đi từ đế lên vai. Với TT, cặp Elbow B01 và Elbow B02 nối bo vai trực tiếp tới motor khuỷu. Với NEMA, Elbow bus nối vai tới driver khuỷu. Dự kiến phân phối nguồn qua đầu nối riêng tại mỗi cụm, không cấp dòng động cơ qua bo ESP. Dây cam là bó dây, không phải quy ước cực dương. Giữ GND tham chiếu chung. Chưa chọn giao thức đồng bộ hai ESP hoặc tạo firmware.
- Với TT, dùng 2 module [Hshop HS2459V](https://hshop.vn/mach-dieu-khien-dong-co-drv8833-dc-motor-driver). Tại mỗi bo dùng D1/D2 của NodeMCU cùng khớp nối AIN1/AIN2, A01/A02 nối motor tại chỗ. Tại vai, D5/D6 nối BIN1/BIN2, B01/B02 nối motor khuỷu. Chỉ bo đế để trống B01/B02 và giữ BIN1/BIN2 ở mức thấp. Kiểm tra STBY trên bo thật. VM 5 V dự kiến, logic cấp riêng, chung GND. Kiểm tra dòng khởi động, dòng kẹt và nhiệt khi vai và khuỷu chạy cùng lúc. Chừa dây tại J2 và neo chống kéo. Bản Flex-TT.sc cũ dùng ba driver, được giữ để đối chiếu.
- Với bước, dùng 3 driver [A4988](https://www.pololu.com/product/1182) minh họa. Hai tín hiệu là STEP/DIR. Mỗi động cơ có một bó bốn lõi cho hai cuộn dây. Dự kiến VMOT 12 V, VDD 3,3 V. Bố trí tụ tối thiểu 47 µF sát VMOT theo hướng dẫn của Pololu, chọn điện áp chịu đựng có dự phòng. Xác minh giới hạn dòng, nhiệt, EN, RESET, SLEEP và vi bước. Không giả định chạy đủ 1,7 A/pha. Không đưa 12 V vào TT, DRV8833 hoặc ESP.
- Khối cắm, tụ, chân mạch và dây là minh họa không gian. Công tắc, cầu chì, nguồn, phân phối nguồn, mạch bảo vệ và ngắt khẩn cần thiết kế riêng. Mô hình không phải sơ đồ chân hay netlist.

## Đổi động cơ tại một khớp

1. Đỡ tay bằng cơ khí. Cắt nguồn motor và USB, chờ tụ xả. Không tháo cắm khi đang có điện.
2. Giữ HubFlex và ba thanh M4 xuyên hộp số trên vòng chia Ø105,5 mm. Nhả vít hãm nối Sun rồi tháo bốn vít M3 của tấm gá, lỗ thông Ø3,5 bố trí hình vuông 50 × 50 mm. Căn đồng tâm khi lắp. Cần kiểm tra lối rút trục, khoảng đặt cờ lê và gầm đế thực tế.
3. Với TT dùng TTplate, đai qua hai cặp khe và TTsocket cho trục dẹt 5,4 × 3,7 mm. Với NEMA dùng N17plate có lỗ tâm Ø23 và bốn lỗ M3 bước 31 mm, N17socket cho trục Ø5 mm. Cả hai đầu ra nối với Sun Ø12. Xác minh chiều dài vít theo [biến thể động cơ](https://www.bastlik.cz/user/documents/upload/datasheet5/datasheet_17HS4401_EN.pdf).
4. Khi đổi khuỷu TT sang NEMA, bổ sung EdgeN17 và thay dây motor dài bằng bó cấp nguồn và tín hiệu. Ở đế và vai, thay đúng module EdgeTT hoặc EdgeN17 với hai lỗ M3 cách nhau 34 mm. Hai lỗ giữ EdgeNode cách nhau 64 mm. Các gá có lỗ thông, đầu vít minh họa, chưa có đủ đai ốc, cơ cấu khóa PCB và cách điện. Giữ nguyên bộ giảm tốc đế 5:1 và hai bộ 25:1. Thay nguồn, dây và cấu hình điều khiển tương ứng. Nếu lắp hỗn hợp cần đường cấp motor riêng từng loại và đầu nối chống nhầm. Chưa kiểm tra bản lai.

## Giới hạn

Các khớp Drive Joint có mốc 0° như V2. Dây là spline cố định nên chỉ kiểm tra ở mốc 0°. Không dùng chiều dài CAD để cắt dây, không quay đế liên tục. Phải bổ sung vòng dây dự phòng, neo chống kéo, kiểm tra giới hạn góc, cọ xát, tản nhiệt và va chạm khi di chuyển. Chưa xác nhận độ bền, khóa trục đầu ra cuối, khả năng giữ tải, in lắp hay chạy điện. Tính lại mô-men cho từng bộ động cơ trước khi thử nâng.

