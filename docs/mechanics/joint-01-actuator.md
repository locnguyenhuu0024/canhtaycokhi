# Khớp khuỷu 01 · Concept actuator và tải thiết kế đề xuất

[Bản lắp cánh tay dài theo phác thảo](arm-01-sketch-concept.md) áp dụng bố trí khớp này ở giữa đế và mặt gá đầu tay.

[Bản lắp actuator SolidCraft](../../mechanical/cad/joint-01/joint-01-actuator-concept.sc) thể hiện khớp quay 1 bậc tự do giữa hai tay đòn. Khung màu xám gắn với tay đòn phía vai. Trục và tai gá màu xanh lam quay cùng tay đòn phía bàn gắp. Động cơ ở dưới, bộ giảm tốc ở giữa, hai vị trí ổ đỡ cùng cụm cảm biến góc đầu ra ở trên.

## Đường truyền mômen và tải

Động cơ → khớp nối trục vào → Sun → Planet → Carrier → khớp kẹp ở trục ra → tai gá cẳng tay. Ring cố định với khung để truyền mômen phản lực về tay đòn phía vai. Lực từ cẳng tay đi qua trục ra, cặp ổ đỡ và thân khớp về khung. Nam châm encoder quay trên trục ra và bo cảm biến đứng yên trên cầu gá.

Bản lắp dựng quanh bộ giảm tốc [Rev A 5:1](joint-01.md) để kiểm tra cách bố trí. Mô tơ, khớp nối, hai ổ đỡ và encoder là hình bao tham chiếu. Chưa chốt mã linh kiện, kết cấu giữ ổ dọc trục và khóa trục, đai ốc/vít, cữ chặn, đường dây, hay cơ cấu giữ tải khi mất nguồn. Hai tai gá biểu diễn giao diện với các tay đòn, chiều dài cẳng tay dùng để tính tải được đo đến tâm từng khối lượng.

## Trường hợp tải đề xuất

Chọn **khớp khuỷu, trục ngang**, vì cần đánh giá mômen nâng của cẳng tay có tải trong một bài thử một khớp. Chọn khoảng cách **200 mm từ trục khuỷu đến tâm payload** cho cấu hình thử nhỏ đặt bàn. Đây là kích thước đề xuất. Đo tới tâm tải thật, kể cả phần nhô của cơ cấu gắp.

| Đầu vào | Giá trị |
| --- | --- |
| Payload tối đa do người dùng nêu | 2 kg |
| Cánh tay đòn của payload | 0,20 m, đề xuất |
| Cẳng tay và cơ cấu gắp | 0,60 kg, tâm khối lượng tại 0,10 m, giả định |
| Chuyển động tham chiếu | 30°/s, gia tốc 2 rad/s², đề xuất |
| Mômen ma sát sơ bộ quy về trục ra | 0,25 N·m, ngân sách giả định để sàng lọc |
| Biên định cỡ sơ bộ | Hệ số 2 trên tải dự đoán cùng chiều bất lợi |

Lấy $q=0$ khi cẳng tay nằm ngang và chiều dương nâng tải. Với $g=9{,}81\ \mathrm{m/s^2}$, tại $q=0$ mômen trọng lực có dấu âm. Độ lớn do payload là $2\times9{,}81\times0{,}20=3{,}924\ \mathrm{N\,m}$. Cộng cẳng tay và cơ cấu gắp cho $|\tau_g|=4{,}513\ \mathrm{N\,m}$. Xấp xỉ các khối lượng tập trung tại tâm cho $J\approx0{,}086\ \mathrm{kg\,m^2}$ và $J\ddot q\approx0{,}172\ \mathrm{N\,m}$ khi bắt đầu nâng theo gia tốc đề xuất. Quán tính riêng quanh tâm khối lượng của các chi tiết được bổ sung khi có hình học và khối lượng CAD. Tổng với ngân sách ma sát là $4{,}935\ \mathrm{N\,m}$. Nhân hệ số 2 được $9{,}869\ \mathrm{N\,m}$, làm tròn thành **10 N·m mục tiêu định cỡ đầu ra**. Giá trị này là đầu vào thiết kế. Định mức liên tục cần tải theo thời gian và thử nhiệt.

## Chọn hướng truyền động

Tại tốc độ trục ra 30°/s (5 rpm) và mốc 10 N·m, ước tính $\tau_m=\tau_{out}/(i\eta)$ cho hai cấu hình đã có mô hình toán trong dự án. Chọn $\eta=0{,}75$ mỗi tầng để minh họa độ nhạy, cần đo lại.

| Phương án | Điểm làm việc ước tính tại motor |
| --- | --- |
| Rev A một tầng 5:1 | 2,67 N·m tại 25 rpm |
| Hai tầng 5:1 nối tiếp, tổng 25:1 | 0,71 N·m tại 125 rpm |

Ưu tiên khảo sát **25:1** cho bản có tải vì yêu cầu mômen motor thấp hơn tại tốc độ đầu ra đã chọn. Tầng cuối, Carrier, chốt và trục ra vẫn phải truyền mômen thiết kế 10 N·m. Bản lắp CAD đang minh họa hình học một tầng. Chuyển sang hai tầng cần tính lại chiều cao khớp, tải răng, tải hướng kính và mômen lật, ổ đỡ, giữ tải khi mất nguồn và góc làm việc. Hoàn tất kiểm tra vật liệu, dung sai, mỏi/creep và bench test trước khi phát hành STL chịu tải.
