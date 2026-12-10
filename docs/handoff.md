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
