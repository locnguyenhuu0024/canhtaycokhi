# Bàn giao · 10/12/2026

## Hoàn thành

P0 có repo, hướng dẫn chung cho Codex/Claude Code, charter, roadmap, curriculum, sổ giả định, phương pháp nghiên cứu và ADR. Bản đặc tả gốc được sao chép nguyên byte và đối chiếu hash với file người dùng cung cấp.

P1 có engine và API local trong `gearbox/`, simulator trong `apps/gearbox-lab/`, ba ô Python có thể chạy trong notebook và suite trong `tests/`. [Bài học](mathematics/planetary-kinematics.md) suy diễn Willis từ vận tốc tiếp tuyến tương đối, giới hạn khe hở từ dây cung, mômen từ cân bằng công suất và involute từ tiếp tuyến vòng cơ sở.

Kết quả mô phỏng một tầng là 5:1, 60 rpm, 0,9 N·m và 90%. Hai tầng là 25:1, 12 rpm, 4,05 N·m và 81%. Mẫu có khoảng cách tâm 22,5 mm, vòng chia Ring 72 mm và khe hở bao đỉnh gần 9,971 mm. Khi tăng lên 6 Planet, điều kiện phase đạt còn khe hở danh nghĩa không đạt.

## Kiểm tra đã thực hiện

| Lệnh hoặc công cụ | Kết quả |
| --- | --- |
| `git init -b main` và `git status --short --branch` | Repo Git khởi tạo trên nhánh `main`. |
| `python -m unittest discover -v` | 16/16 pass trên Python 3.12.10. Kiểm tra hình học, Willis và hai cặp tiếp xúc, dấu, tốc độ 0, công suất, schema JSON và thực thi ba ô notebook. Đã sửa test notebook để thu Unicode vào bộ nhớ sau lần đầu gặp encoding cp1252 của terminal. |
| `node --check apps/gearbox-lab/lab.js` | Pass trên Node 22.21.0. |
| `python -m gearbox.server --port 0` + HTTP loopback | HTML/CSS/JS và mẫu trả 200; JSON hỏng trả 400; hiệu suất ngoài miền trả 422. |
| Chrome headless 159.0.8154.59 qua DevTools | Qua mẫu chuẩn, thay đổi frame Canvas, tạm dừng/chạy, reduced motion, hai tầng, tải và đọc lại JSON, rpm âm/0, cảnh báo khe hở, lỗi hiệu suất, trả về mẫu, chiều rộng 375 px và Tab giữa các ô nhập. |

Để lặp kiểm tra UI, chạy từ gốc repo theo [README](../README.md). Với mẫu, đối chiếu 5:1, 60 rpm và 0,9 N·m. Đổi sang 2 tầng, tải JSON và đối chiếu 25:1. Nhập −300 rồi 0 rpm. Đặt số Planet = 6 để xem clearance lỗi và kết quả công suất trống. Nhập hiệu suất 0 để kiểm tra trạng thái lỗi của ô. Chọn dùng mẫu để đưa UI về baseline.

## Giới hạn và trạng thái môi trường

Máy có Python, Node, Git và Chrome. Kiểm tra môi trường ban đầu không tìm thấy FreeCAD trong PATH hoặc thư mục cài đặt tiêu chuẩn đã kiểm tra. Lệnh npm qua shim báo lỗi phân giải module; runtime và kiểm thử dự án không cần npm. Notebook đã kiểm chứng bằng Python. Phiên này chưa kiểm tra frontend Jupyter, CAD, thiết bị vật lý, hiệu suất đo hoặc khả năng chịu tải.

Vòng đỉnh chỉ kiểm tra bao bảo thủ. Chưa phân tích undercut, internal interference, contact ratio, backlash, root fillet, dung sai và tải cơ khí. Animation chỉ mô tả vòng chia tầng đầu. Đường thân khai minh họa một flank về mặt hình học. Công cụ xuất JSON mô phỏng.

## Mốc đề xuất

P2 mở đầu bằng xác nhận load case, tốc độ, chu kỳ tải và điều kiện bench rồi lập worksheet theo khớp. Sau đó mới lập mô hình CAD tham số, đối chiếu interference và dung sai, và xem BOM dự kiến theo [gate P2](../ROADMAP.md) cùng [sổ giả định](assumptions.md).

## Cập nhật Gearbox Lab · Đổi số răng Sun

Lab mặc định liên kết Ring với số răng Sun/Planet; người dùng có thể tắt liên kết để nhập Ring tay. Nếu lắp đều hoặc khe hở không đạt, engine tìm số Planet gần nhất qua cả hai kiểm tra và trả về trường tùy chọn `suggested_planet_count` trong bản ghi JSON. Giao diện áp dụng gợi ý khi người dùng chọn nút tính tương ứng.

`python -B -m unittest discover -v` đạt 18/18; `node --check apps/gearbox-lab/lab.js` đạt. Chrome headless đã chạy thành công với Sun 21 → Ring 75, giữ 3 Planet; Sun 19 → Ring 73, áp dụng 2 Planet cho kết quả 4,84211:1. Đã thử cả Ring nhập tay sai, giới hạn Ring tự tính và khôi phục cấu hình mẫu.

## P2 · Khớp hành tinh 01 · Rev A

Đã mở P2 cho mẫu quay tay không tải. Giữ số răng 18/27/72 của P1, chọn module 1,25 mm và dựng trong SolidCraft 0.58.0. Đã lưu CAD nguồn, bản lắp STEP, STL từng chi tiết và coupon đo fit. Xem [thiết kế và BOM dự kiến](mechanics/joint-01.md) cùng [thiết bị và vật liệu in](mechanics/printing.md).

| Lệnh hoặc công cụ | Kết quả |
| --- | --- |
| `python mechanical/cad/joint-01/build.py` | 8 chi tiết gồm coupon được xuất thành cặp SolidCraft/STL. SolidCraft báo mỗi chi tiết là một khối kín có thể đo. Mesh STL đạt kiểm tra cạnh ghép đôi ở độ phân giải 0,0001 mm và mặt đáy tại $z=0$. |
| `inspect.interference` qua script dựng | 11 tư thế Carrier từ 0° đến 5°, bước 0,5°, không phát hiện thể tích giao giữa các chi tiết CAD và không có cặp bỏ kiểm tra. Tư thế dựng đầu tiên cho thấy lệch pha ở Ring và Planet. Đã chỉnh pha và chạy lại. |
| `solidcraft-cli eval` và `textconv` | Mở lại bản lắp `.sc` và `.step`, mỗi bản có 9 solid kín với thể tích khớp đến 0,01 mm³. Tệp `.sc` dùng đường dẫn tương đối cho các link chi tiết. |
| `python -m unittest discover -v` | 18/18 pass. |
| `node --check apps/gearbox-lab/lab.js` | Pass. |
| `file.slicers` qua SolidCraft CLI | Danh sách trống. Chưa xác nhận profile, lớp in và fit trên Creality Print hoặc thiết bị thực. |

Kiểm tra giao thoa lấy mẫu rời rạc trên solid danh nghĩa. Phần cứng tháo rời có trong BOM và kích thước lắp đã ghi, chưa có mô hình solid của vít, đai ốc, bạc hoặc vòng chặn trong bản lắp. Khe hở, hành trình dọc trục, ren ăn và lực cản quay tay cần xác nhận bằng chi tiết thật. Bước P3 là in coupon cùng profile dự kiến, cập nhật kích thước nếu cần và thử lắp quay tay trước khi cân nhắc tải hoặc motor.

### Quy trình CAD qua MCP

Đã chuyển quy trình thao tác CAD sang SolidCraft MCP. `inspect_design` xác nhận phiên headless phản hồi. Trên desktop, SolidCraft chạy với `--control 7878`. MCP kết nối qua loopback với `--connect 127.0.0.1:7878` và `--allow-path` giới hạn vào thư mục CAD khớp 01. `doc.open` mở bản lắp trong tab `joint-01`, báo 0 lỗi. `inspect_design` xác nhận đủ 9 khối và tài liệu không có thay đổi chưa lưu. Script CLI vẫn dùng để tái lập Rev A. `python -m unittest discover -v` đạt 18/18.

### Bản xem 3D bung chi tiết

Đã tạo bản sao `joint-01-exploded.sc` qua SolidCraft MCP. `appearance.assign` gán màu theo nhóm cơ khí và `explode.create` lưu góc xem `Joint 01 · Exploded`. `solidcraft-cli snapshot` kết xuất ảnh minh họa từ góc xem đã lưu. Bản xem dùng 9 khối của CAD Rev A. Vít, bạc và vòng chặn được mô tả trong BOM. `python -m unittest discover -v` đạt 18/18.

### Concept actuator khuỷu 01

Dựng và lưu `joint-01-actuator-concept.sc` qua SolidCraft MCP, bổ sung cụm động cơ và khớp nối, hai tai gá, trục và cặp ổ đỡ đầu ra, nam châm và bo encoder. `inspect.interference` kiểm tra 22 khối ở tư thế tham chiếu, báo 0 giao thoa và 0 cặp bỏ qua. `solidcraft-cli snapshot` kết xuất hình tổng thể và mặt cắt $x=0$. `python -m unittest discover -v` đạt 18/18.

[Worksheet tải](mechanics/joint-01-actuator.md) dùng payload 2 kg, đề xuất khuỷu trục ngang với tâm tải cách trục 200 mm. Từ các giả định đã ghi, mômen trọng lực 4,513 N·m và mục tiêu định cỡ 10 N·m. Hướng khảo sát có tải là truyền động 25:1. CAD concept đang dùng một tầng 5:1 để xem bố trí. Kiểm tra CAD tĩnh chưa bao gồm hành trình quay, chọn phần cứng, kiểm chứng sức bền hay in mẫu có tải.

### Cánh tay dài theo phác thảo

Dùng SolidCraft MCP để dựng [bản lắp theo phác thảo](mechanics/arm-01-sketch-concept.md) trong tệp `arm-01-sketch-concept.sc`. Tạo hai đoạn 200 mm, đế bầu dục, một khớp tròn ở khuỷu, khoang motor phía sau và mặt gá đầu tay. Bộ giảm tốc Rev A được lắp dưới dạng cụm liên kết bên trong. Sau khi mở đường hở cho khớp nối qua mặt bích sau, `inspect.interference` kiểm tra 24 khối, báo 0 giao thoa và 0 cặp bỏ qua ở tư thế tham chiếu. `solidcraft-cli eval` mở lại và đo được 24 solid kín. `solidcraft-cli snapshot` xuất góc chính diện và góc trục đo. `python -m unittest discover -v` đạt 18/18. Bản concept ghi vị trí lắp danh nghĩa. Hành trình, tải 2 kg và độ bền chưa được xác nhận.

### Cấu hình thử với 28BYJ-48 5 V

Dùng SolidCraft MCP tạo và lưu `arm-01-28byj48-bench.sc` với [mặt gá, cữ và khớp nối cho motor người dùng chọn](mechanics/arm-01-28byj48-bench.md). `inspect.interference` kiểm tra 29 khối ở tư thế tham chiếu, báo 0 giao thoa và 0 cặp bỏ qua. `solidcraft-cli eval` mở lại và đo được 29 solid kín. `solidcraft-cli snapshot` xuất mặt cắt $x=100$. `python -m unittest discover -v` đạt 18/18. Các kích thước từ datasheet là tham chiếu. Mẫu motor, fit in và mômen thực chưa đo. Bước thử có điện cần tháo cẳng tay hoặc đỡ phần quay để bỏ tải trọng lực quanh khuỷu. Mục đích là đo chiều quay và tỷ số của cụm 5:1.

### P3 · Bộ STL gá bàn 28BYJ-48

Tạo tab riêng `joint-01-28byj48-print-bench.sc` qua SolidCraft MCP. `inspect.interference` sau khi thêm lối vào cho đoạn trục tròn của motor báo 0 giao thoa trên 19 khối, 0 cặp bỏ qua. `body.print_faces` báo đủ năm mặt in, `file.export` xuất năm STL mới. SolidCraft báo hai cảnh báo góc tam giác ở tấm gá và khớp nối. Kiểm tra STL bằng `check_stl` của script Rev A cho toàn bộ 13 file đã qua kiểm tra cạnh ghép đôi và mặt đáy $z=0$. Biên lớn nhất theo từng trục trong bộ chi tiết là 117,99 × 117,98 × 32,00 mm. `python -m unittest discover -v` đạt 18/18. `file.slicers` trả danh sách trống. Xem [danh sách in, số lượng và thứ tự lắp](mechanics/print-28byj48-bench.md). Chưa slice, in hoặc thử fit trên phần cứng thật.

### File 3MF nhiều bàn

Gom 13 mesh STL thành 19 chi tiết trên ba bàn, với 2, 4 và 13 chi tiết tương ứng. Kiểm tra lại đóng gói ZIP/XML, số lượng, kích thước và khoảng cách giữa các bao chi tiết. `solidcraft-cli run` với `file.insert_mesh` nhận đủ 19 chi tiết. Lần mở đầu trong Creality Print tự căn lại bố cục do thiếu profile. Sau khi thêm profile SparkX i7, Creality Print 7.3 hiển thị đúng cả ba bàn trong vùng in, với đầu phun 0,4 mm, lớp 0,20 mm và Hyper PLA. Lưu file đã kiểm tra vào [thư mục in](../mechanical/cad/joint-01/print/RAM-R01-28BYJ48-SparkX-i7.3mf) và đối chiếu SHA-256. Phiên này kiểm tra bố cục trong Prepare. Chưa xác nhận slice hay thao tác in. `python -m unittest discover -v` đạt 18/18.

### Bổ sung tay đòn vào cùng file 3MF

Dùng SolidCraft MCP tạo `arm-01-print-fit.sc` và xuất bốn STL cho đế có càng, tay dưới, tay trên và cữ 16 mm. Tay dưới dùng biên dạng liền và bỏ cửa giảm khối lượng sau khi mesh có cạnh dùng chung bởi bốn tam giác. `check_stl` xác nhận cả bốn mesh cuối và mặt đáy. `inspect.interference` báo 0 giao thoa và 0 cặp bỏ qua ở tư thế lắp. `file.insert_mesh` mở lại đủ 25 chi tiết gồm các bản nhân. Creality Print 7.3 hiển thị đúng sáu bàn trong Prepare. Đã thay file 3MF ở đường dẫn cũ bằng đúng bản đã mở kiểm tra, đối chiếu hash sau khi sao chép. `python -m unittest discover -v` đạt 18/18. Bản này dành cho kiểm tra lắp và quay có đỡ. Chưa xác nhận slice, in thực tế hay tải 2 kg.

### P2 · Bố trí ba trục RAM-R01 3R

Mở [bản NEMA 17](../mechanical/cad/arm-3r/RAM-R01-3R-NEMA17.sc) cùng thư mục với các tệp nguồn. [Bản gọn](../mechanical/cad/arm-3r/RAM-R01-3R.sc) chỉ có cơ cấu. Hai bản dùng cùng kích thước tay. Đây là concept hình học P2 để thử tư thế. Chưa mở mô phỏng động lực học P8.

- Trong SolidCraft, thay góc J1 Yaw, J2 Shoulder, J3 Elbow bằng Drive Joint. Quy tắc bàn tay phải quanh trục \(+Z\) cho đế và \(-Y\) cục bộ cho vai, khuỷu. Ở ba góc đặt bằng 0, tay trên nghiêng \(60^\circ\), cẳng tay nghiêng \(-15^\circ\) so với phương ngang. Khoảng tâm vai đến khuỷu 180 mm, khuỷu đến mặt bích 150 mm. Bích Ø62 dày 8 mm, bốn lỗ Ø4,5 trên hình vuông 32 mm. Các khớp quay đại diện đầu ra. Mỗi hộp số là một cụm cứng.
- Gá Adapter dùng chung ba vị trí. Mặt dày 6 mm, lỗ giữa Ø23, bốn lỗ thông Ø3,5 tại \((\pm15{,}5,\pm15{,}5)\) mm so với tâm. Bắt bốn vít M3 từ phía hộp số vào motor trước khi ráp gá. Chọn chiều dài theo độ sâu ren thực. Ba trụ gá có lỗ Ø4,6 trên vòng chia Ø105,5 cách nhau 120° để bắt M4 xuyên cụm. Cần kiểm tra chỗ cho đầu vít, đai ốc và dụng cụ. Mô hình motor giả định thân 42,4 × 42,4 × 40 mm, trục Ø5 dài 24 mm theo [bản vẽ MotionKing](https://www.bastlik.cz/user/documents/upload/datasheet5/datasheet_17HS4401_EN.pdf). Đối chiếu biến thể mua thực.
- Cần bổ sung khớp nối trục Ø5 sang Sun Ø12 (hai đầu cách nhau 3 mm), cơ cấu khóa trục đầu ra Ø16 vào tay, ổ đỡ, vít và dây. Chưa thể truyền tải với bản hiện tại.
- Với Ring cố định, \(i=1+72/18=5\), nên \(\Delta q=\Delta\theta_m/5\). Servo định vị cần quay 2,5 vòng cho hành trình khớp 180°. Cần thay gá và đầu nối theo servo. Với 17HS4401, riêng motor khuỷu giả định 280 g khi tay trên nằm ngang tạo mô-men trọng lực tại vai có độ lớn \(0{,}280\times9{,}81\times0{,}180\approx0{,}49\,\mathrm{N\,m}\). Mô-men giữ 0,40 N·m cho giới hạn lý tưởng tĩnh 2,0 N·m sau giảm tốc. Chưa trừ tổn thất hay tính các khối lượng còn lại. Cần cân chi tiết, tính mô-men theo tốc độ, tải và hệ số dự phòng trước khi chọn motor.

SolidCraft MCP đã lưu và kiểm tra lại bằng `inspect_design`. Bản gọn có 31 khối, bản có motor có 37 khối thể tích dương, STEP tương ứng có 31 và 37 solid. Đã sửa giao 2 mm giữa đáy và động cơ bằng lỗ Ø70. Chạy `joint.drive` và `inspect.interference` tại (30, −20, 25), (−35, 15, −35), (0, 0, 0) độ cho cả hai bản, mỗi lần 0 giao và 0 cặp bỏ qua. Chưa quét toàn bộ hành trình. STL toàn cụm gọn chỉ để xem, có cảnh báo góc lưới. Adapter.stl đặt đáy tại Z=0, cảnh báo giới hạn số điểm nhưng đạt góc yêu cầu, qua `check_stl` trong `joint-01/build.py`. Chạy `python -m unittest discover -v` đạt 18/18. Chưa slice, in, đo hay chạy thiết bị.

### P2 · V2 TT48

[Thiết kế và giả định](../mechanical/cad/arm-3r-v2-tt/README.md). SolidCraft MCP đã lưu bản riêng, dùng inspect_design xác nhận 62 khối thể tích dương, ba khớp xoay, không lỗi timeline. STEP có 62 solid. joint.drive và inspect.interference tại (0,0,0), (30,−20,25), (−35,15,−35), (0,−60,75) độ đều trả 0 giao, 0 cặp bỏ qua. Đã đưa về mốc 0. Chưa quét liên tục. check_stl từ joint-01/build.py đạt 4/4 STL mới, Saddle có cảnh báo giới hạn điểm trên ba mặt vẫn đạt góc 25°. python -m unittest discover -v đạt 18/18. Chưa slice, đo hay chạy thật. Tiếp theo đo tâm trục TT, thử hốc nối, cân cụm khuỷu và xác nhận mô-men vai.

### V2 TT48 · Sơ đồ thử điện trên bàn

[PDF đấu dây](mechanics/tt48-wiring.pdf) và [HTML nguồn](mechanics/tt48-wiring.html) dùng một NodeMCU, hai Pololu DRV8833 #2130 và ba TT48. Động cơ thứ tư dự phòng. Nguồn 5 V / 5 A là dự toán. Chrome headless --print-to-pdf xuất một trang, python -m unittest discover -v đạt 18/18. Chưa đấu điện hoặc kiểm tra firmware. Cần xác nhận chân module thực, dòng kẹt và nhiệt trước khi chạy tải, thêm phản hồi góc và chống rơi trước khi thử trên tay.

### P2 · Khay điện V2 HS2459V

[CAD, đường dây và sơ đồ tương tác](../mechanical/cad/arm-3r-v2-tt/wiring/README.md). SolidCraft MCP file.save, inspect_design và file.export_step cho 193 khối thể tích dương, không lỗi timeline và 193 MANIFOLD_SOLID_BREP. inspect.interference giữa 131 khối điện và 62 khối cơ ở tư thế 0° cho sáu tiếp xúc đầu dây với đúng ba TT48, không cặp bỏ qua. Kiểm tra riêng 30 dây ngoài USB sau chỉnh còn bảy giao ở các chân chung cùng đường điện. Đã thử năm nút lọc HTML với DOM giả lập. python -m unittest discover -v đạt 18/18. Chưa đo bo, xác minh thứ tự chân hoặc STBY, chưa kiểm thử đường dây khi tay chuyển động. Đo trước khi chốt gá và neo dây.

### P2 · Flex V3 · Điện tử trên khớp

[Hồ sơ và hướng dẫn](../mechanical/cad/arm-3r-v3/README.md). Bỏ khay và tấm lớn. Hai NodeMCU nằm trên đế và vai, khuỷu chỉ mang driver. Dự kiến ba DRV8833 hoặc ba A4988. HubFlex chung, đổi đĩa gá, khớp nối và driver theo motor. SolidCraft MCP file.save, inspect_design và file.export_step → Flex-TT 226 khối, Flex-N17 238 khối, mỗi tệp ba khớp xoay, không lỗi timeline. STEP có đủ số solid và không phát hiện thiếu đường dẫn .sc tương đối. inspect.interference tại mốc 0° trên 65 khối cơ mỗi bản không phát hiện giao. Giữa điện và cơ chỉ có sáu đầu dây TT hoặc ba bó dây bước chạm motor. Giữa các cụm điện với skip_within occurrence chỉ có chín điểm chạm vào đầu cắm. Không cặp bỏ qua trong các nhóm kiểm tra. python -m unittest discover -v đạt 18/18. Cần đo bo, thêm khóa giữ, kiểm tra tháo cụm thực tế, vòng dây khi chuyển động, dòng và mô-men trước khi thử tải.

### Flex TT · Hai DRV8833

[Flex-TT-2D.sc](../mechanical/cad/arm-3r-v3/Flex-TT-2D.sc) thay cấu hình ba driver TT, giữ nguyên bản NEMA. Kênh A bo đế chạy J1. Bo vai dùng A cho J2 và B cho J3. SolidCraft MCP inspect_design ghi nhận 205 khối kín, hai EdgeTT PCB và hai NodeMCU, không lỗi timeline. inspect.interference cho riêng hai dây mới với phần còn lại tại mốc 0° chỉ thấy bốn tiếp xúc đầu dây, hai dây không giao nhau. Cần thử hành trình dây qua vai, đo dòng và nhiệt khi chạy đồng thời. Chưa chạy thiết bị.

### Flex V4 · Thu ngắn và khép vỏ

[Hồ sơ V4](../mechanical/cad/arm-3r-v4/README.md). Dùng SolidCraft MCP thay Bridge và Relay bằng DirectSun liền đĩa và vỏ ghép sát, giảm thân hai tầng từ 92 xuống 52 mm. Cẳng tay dịch 20 mm dọc trục khuỷu. file.save, inspect_design, file.export_step cho 197 khối kín TT và 230 khối kín N17, STEP đủ số solid, các tham chiếu .sc đều có trong thư mục. inspect.interference ở mốc 0° không phát hiện giao trong 57 khối cơ mỗi bản. Giữa cơ và điện chỉ có đầu dây chạm motor, giữa các cụm điện chỉ chạm tại giắc và chân. joint.drive tại (0,−60,75), (−35,15,−35) rồi về (0,0,0) độ, kiểm tra giữa cụm cơ với skip_within occurrence không có giao hoặc cặp bỏ qua ngoài phạm vi loại trừ. Dây tĩnh chỉ kiểm tra ở mốc gốc. python -m unittest discover -v đạt 18/18. Tiếp theo thử lắp DirectSun và kiểm tra khe, vít, tải lệch tâm cùng đường đi dây. Chưa in hoặc đo thực tế.

### V4 · Creality SparkX i7 một màu · PETG Basic

[Một dự án 3MF, 11 bàn](../mechanical/cad/arm-3r-v4/print/Flex4-SparkX-i7-PETG-Basic.3mf). Bàn 01–09 dùng chung 50 chi tiết. Bản TT hai DRV8833 dùng thêm 10, tổng 58. Bản NEMA 17 dùng thêm 11 thay cho 10, tổng 59. Không in cả 11 bàn nếu chỉ làm một tay. Chỉ gồm chi tiết cơ khí và giá đỡ in, không gồm hình bao mạch, dây, động cơ hay vít.

SolidCraft MCP inspect_design và file.export_stl xuất 22 mẫu với chord 0,025 mm. Một số mặt đạt giới hạn điểm nhưng vẫn đạt yêu cầu góc 25°. Đóng gói theo cấu trúc dự án 3MF joint-01. Kiểm tra ZIP/XML bằng Python sau áp dụng transform cho 67 bản đặt trên bàn, thể tích dương, mỗi cạnh có hai hướng đối nhau, min Z = 0, lề tối thiểu 7 mm, cách nhau theo hộp bao ít nhất 8 mm. Đối chiếu số lượng từng loại khớp cả hai bản CAD. Creality Print 7.3 đã mở ở Prepare đúng 11 bàn. Dùng preset có sẵn SPARKX i7 0.4 nozzle, 0,20 mm Standard, một filament Generic PETG vì chưa có PETG Basic riêng cho máy này. Tệp đặt support tự động cho Stand, Turret4, Forearm và các gá Edge. Chưa slice hoặc gửi in. Cần kiểm tra nhãn cuộn, support và đường chạy sau khi slice, thử độ khít trước khi sản xuất đủ bộ.

### V4 TT · Vật tư thử rời

[Bảng linh kiện](../mechanical/cad/arm-3r-v4/Flex4-TT-BOM.xlsx) tách bộ thử quay tay một tầng và cả tay TT. Đọc lại 3MF và openpyxl xác nhận 9 chi tiết thử và 58 chi tiết toàn tay. SolidCraft inspect_design cho thấy OutShell J1 kết thúc Z=116, mâm bắt đầu Z=117 mm. Phải xử lý đầu vít M4 trước khi ráp cả đế, xác minh giữ trục và ổ đỡ. Chưa chọn vòng bi, chưa in hay thử tải. python -m unittest discover -v đạt 18/18.
