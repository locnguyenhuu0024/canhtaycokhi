# Khớp hành tinh 01 · Rev A

**Mục tiêu P2:** bản mẫu thử lắp và quay tay không tải. Ring đứng yên giữa hai nắp, Sun nhận chuyển động và cặp đĩa Carrier truyền chuyển động ra cổ trục. Ba Planet quay trên bạc trụ trơn. Hai cổ trục chạy trực tiếp trong nắp in để thử fit. Trạng thái sử dụng linh kiện và dung sai sẽ được xác nhận bằng coupon và bench test P3.

[Concept khớp khuỷu hoàn chỉnh](joint-01-actuator.md) đặt bộ giảm tốc này vào cụm có động cơ, ổ đỡ, trục ra, encoder và hai tai gá.

## Tệp thiết kế

- [Bản lắp SolidCraft](../../mechanical/cad/joint-01/joint-01.sc) và [STEP bản lắp](../../mechanical/cad/joint-01/joint-01.step). Giữ các tệp `.sc` trong cùng thư mục để SolidCraft đọc các chi tiết được liên kết.
- [Bản xem 3D bung chi tiết](../../mechanical/cad/joint-01/joint-01-exploded.sc) dùng góc xem `Joint 01 · Exploded` trong SolidCraft. Nắp màu xám, Carrier màu xanh lam, Ring màu cam nâu, Sun màu vàng và Planet màu xanh lục. Bản xem gồm 9 khối của Rev A. Phần cứng rời xem trong BOM bên dưới.
- Chỉnh CAD qua [SolidCraft MCP](printing.md#thao-tác-solidcraft-qua-mcp). [Script CLI của Rev A](../../mechanical/cad/joint-01/build.py) tái lập cấu hình và phép kiểm tra đã bàn giao. Tại gốc dự án, chạy `python mechanical/cad/joint-01/build.py`. Dùng `--out` để ghi kết quả tái lập vào thư mục riêng.
- [Quy trình in và coupon](printing.md). STL từng chi tiết đã đặt mặt in tại $z=0$. Bản lắp lưu một tư thế tham chiếu tĩnh.

| Chi tiết | Số lượng | Kích thước danh nghĩa | Tệp |
| --- | ---: | --- | --- |
| Sun và trục vào | 1 | 18 răng, cổ Ø12 mm, vai chặn Ø17 mm, đầu trục nhô 12 mm | [CAD](../../mechanical/cad/joint-01/sun.sc) · [STL](../../mechanical/cad/joint-01/sun.stl) |
| Planet | 3 | 27 răng, lỗ Ø5,35 mm | [CAD](../../mechanical/cad/joint-01/planet.sc) · [STL](../../mechanical/cad/joint-01/planet.stl) |
| Ring | 1 | 72 răng, Ø112,125 mm ngoài, 3 lỗ Ø4,5 mm trên vòng bulông Ø105,5 mm | [CAD](../../mechanical/cad/joint-01/ring.sc) · [STL](../../mechanical/cad/joint-01/ring.stl) |
| Carrier phía vào | 1 | Ø72 × 5 mm, lỗ qua vai Ø19 mm, 3 ổ chìm đầu vít Ø5,9 × 3,5 mm | [CAD](../../mechanical/cad/joint-01/input-carrier.sc) · [STL](../../mechanical/cad/joint-01/input-carrier.stl) |
| Carrier phía ra và trục ra | 1 | Ø72 × 5 mm, cổ trục Ø16 mm, 3 ổ chìm lục giác 5,9 mm qua hai mặt phẳng, sâu 3 mm | [CAD](../../mechanical/cad/joint-01/output-carrier.sc) · [STL](../../mechanical/cad/joint-01/output-carrier.stl) |
| Nắp phía vào | 1 | Ø112,125 mm ngoài, lỗ Ø12,45 mm, 3 gối kê cao 6 mm trên nắp dày 5 mm | [CAD](../../mechanical/cad/joint-01/input-cap.sc) · [STL](../../mechanical/cad/joint-01/input-cap.stl) |
| Nắp phía ra | 1 | Cùng kích thước ngoài, lỗ Ø16,45 mm | [CAD](../../mechanical/cad/joint-01/output-cap.sc) · [STL](../../mechanical/cad/joint-01/output-cap.stl) |

Kích thước bao thân là Ø112,125 × 31 mm. Hai đầu trục kéo dài bao dọc trục từ $-12$ đến $44,5$ mm trước khi thêm phần cứng rời. Dùng một trục $+Z$ từ phía vào đến phía ra. Góc dương ngược chiều kim đồng hồ khi nhìn từ phía $+Z$ về gốc. Tọa độ và kích thước CAD dùng mm.

## Worksheet tải và điều kiện thử

Giá trị tải ngoài đặt cho P3 là 0 kg. Quay tay chậm theo cả hai chiều, giữ Ring đứng yên. Chênh lệch lực cản quan sát được gồm ma sát lỗ/trục và mặt đầu, trọng lượng bản thân chi tiết, cùng ảnh hưởng sai số hình học và in.

Để chuyển sang bài toán có tải, cần xác nhận khớp lắp ở đâu, tư thế bất lợi, khối lượng và vị trí tâm khối lượng của từng link, actuator và payload, tốc độ, gia tốc, chu kỳ làm việc, độ rơ cho phép và không gian lắp. Với trục ngang trong mặt phẳng thử của tay máy, lấy $q=0$ khi link vươn ngang. Độ lớn mômen trọng lực tĩnh ở tư thế ngang là $g\sum_j m_j r_j$, với $m_j$ tính bằng kg, $r_j$ là cánh tay đòn tính bằng m, $g$ tính bằng m/s² và kết quả theo N·m. Chiều mômen được xác định bằng $\sum_j(\mathbf r_j\times m_j\mathbf g)\cdot\hat{\mathbf z}$. Bổ sung quán tính, ma sát và tải hướng kính trước khi chọn ổ đỡ và định cỡ cơ khí.

## Kiểm tra hình học danh nghĩa

- Module $m=1{,}25$ mm, góc áp lực $\alpha=20^\circ$, răng thẳng rộng 9 mm, dịch chỉnh 0. Mẫu số răng lấy từ P1. $Z_r=Z_s+2Z_p=72$, khoảng cách tâm $a=m(Z_s+Z_p)/2=28{,}125$ mm. Điều kiện chia đều $(Z_s+Z_r)/3=30$, khe hở bao đỉnh giữa hai Planet kề $a\sqrt3-m(Z_p+2)=12{,}464$ mm.
- Với Ring đứng yên, $\omega_s/\omega_c=5$ và $\omega_p/\omega_c=1-Z_r/Z_p=-5/3$, với các vận tốc đều đo trong hệ quy chiếu đứng yên. Sau $5^\circ$ ở Carrier, mỗi cặp răng tiến qua một chu kỳ danh nghĩa.
- Ngưỡng undercut theo thanh răng chuẩn $2/\sin^2\alpha\approx17{,}10$ răng. Sun và Planet vượt ngưỡng. Với $r_b=r\cos\alpha$, $L=\sqrt{r_a^2-r_b^2}$ và $p_b=\pi m\cos\alpha$, contact ratio danh nghĩa là $(L_s+L_p-a\sin\alpha)/p_b=1{,}580$ cho Sun–Planet, và $(L_p-L_r+a\sin\alpha)/p_b=1{,}944$ cho Planet–Ring. Các giá trị dùng bán kính đỉnh tiêu chuẩn. Đường tác dụng khi đỉnh Ring bắt đầu tiếp xúc cách điểm tiếp tuyến vòng cơ sở Planet $L_r-a\sin\alpha=1{,}603$ mm. Chênh 45 răng vượt ngưỡng sàng lọc giao thoa trochoid của cặp tiêu chuẩn 20°. [KHK, giao thoa răng trong](https://khkgears.us/media/beqhhrye/gear-solutions_khk_internal-ring-gears-design-and-considerations.pdf)
- Tạo mặt răng và chuyển tiếp chân răng bằng `gear.insert` của SolidCraft với `flank_points=12` và clearance chân răng danh nghĩa $0{,}25m=0{,}3125$ mm. Tham số `backlash` lần lượt là 0,16 mm tại Sun, 0,16 mm tại Planet và 0,12 mm tại Ring. Độ rơ lắp và sức bền chân răng cần đo hoặc phân tích riêng.
- Bạc dài 10 mm giữa hai Carrier đóng vai trò cữ khi siết. Planet rộng 9 mm có tổng hành trình dọc trục danh nghĩa 1 mm trước khi thêm shim. Mỗi mặt ngoài Carrier cách nắp 0,5 mm. Bạc Ø5 trong lỗ Ø5,35 tạo khe hở đường kính 0,35 mm. Hai lỗ nắp cho khe hở đường kính 0,45 mm ở trạng thái CAD.

## BOM dự kiến và lắp thử

| Phần cứng | SL | Yêu cầu kiểm tra |
| --- | ---: | --- |
| Bạc trụ trơn | 3 | OD 5 mm, ID đủ cho M3, dài 10 mm. Đo từng bạc để ghép với coupon. |
| Vít lục giác chìm đầu trụ M3 × 16 và đai ốc M3 | 3 bộ | Đầu vít Ø tối đa 5,9 mm, cao tối đa 3,5 mm. Đo chiều dài dưới đầu và đầu ren sau khi siết để xác nhận ren ăn đủ, phần cứng nằm trong hốc. |
| Vít M4 × 40, đai ốc và vòng đệm M4 | 3 bộ | Kẹp hai nắp qua Ring. Đo chiều dài kẹp và chiều cao đầu vít thực. |
| Vòng chặn trục rời Ø12 mm | 1 | Lắp ngoài nắp phía vào. Chỉnh để Sun có hành trình nhỏ theo trục và quay tự do. |

1. Thử riêng từng lỗ và cổ trục bằng coupon. Giũa ba via mặt đầu nếu cần, ghi lại thay đổi. Gá hai Carrier bằng ba vít M3 với bạc giữa hai đĩa, ba Planet quay trên bạc và đai ốc ngồi trong hốc lục giác. Kiểm tra hành trình dọc trục từng Planet.
2. Luồn Sun qua Carrier phía vào, đặt cụm vào nắp dưới. Hạ Ring dọc trục, xoay nhẹ Sun và từng Planet để vào răng. Đặt nắp trên qua trục ra. Siết ba vít M4 đều rồi chỉnh vòng chặn Sun.
3. Đánh dấu đầu vào và đầu ra. Giữ Ring và quay 5 vòng đầu vào để đối chiếu 1 vòng đầu ra cùng chiều. Lặp theo chiều ngược lại. Ghi vị trí kẹt, độ lệch tỷ số, độ rơ khi đảo chiều, vật liệu và profile in. Dừng tại vị trí có cản rõ để kiểm tra từng cặp chi tiết.
