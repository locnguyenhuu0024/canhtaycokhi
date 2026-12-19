# RAM-R01 V2 · Ba động cơ TT hai trục

Mở [bản lắp](RAM-R01-V2-TT48.sc) trong SolidCraft, giữ các tệp .sc cùng thư mục để cập nhật liên kết. [STEP](RAM-R01-V2-TT48.step) là bản tĩnh. [Góc trước](preview.png) và [góc sau](rear.png) lấy từ hình xem trước CAD. Đây là concept kiểm tra bố trí P2, chưa chốt phần cứng.

| Khớp | Tầng hành tinh 18/27/72 | Tỉ số từ trục TT | Tốc độ tính từ 208 rpm |
|---|---|---|---|
| J1 Yaw | 1 | 5:1 | 41,6 rpm |
| J2 Shoulder | 2 | 25:1 | 8,32 rpm |
| J3 Elbow | 2 | 25:1 | 8,32 rpm |

Với vành răng cố định, vào Sun và ra Carrier, mỗi tầng có \(i=1+72/18=5\). [Nshop](https://nshopvn.com/product/dong-co-dc-giam-toc-vang-2-truc-148/) nêu 208 rpm tại 5 V ở đầu ra TT, đã gồm giảm tốc 1:48. Đây là phép tính tỉ số, chưa đo tốc độ dưới tải.

Trong Drive Joint, J1 dương quanh \(+Z\), J2 và J3 quanh \(-Y\) cục bộ theo quy tắc bàn tay phải. Mốc 0 có tay trên nghiêng 60° và cẳng tay −15° so với phương ngang. Giữ khoảng tâm 180 mm và 150 mm tới bích trống Ø62 của V1. Mỗi hộp số và động cơ đi cùng phần vỏ dưới dạng cụm cứng. Chỉ ba góc đầu ra chuyển động, chưa mô phỏng ăn khớp.

## Chi tiết thử lắp

- TT48D ×3 là hình bao theo ảnh người dùng, thân 64 × 19 × 22,6 mm, hai đầu trục nhô 8 mm mỗi bên, Ø5,4 vát còn 3,7 mm. Tạm đặt tâm cách đầu hộp 12 mm, giữa chiều cao. Đo lại vị trí tâm, gờ trục, tai nhựa, dây và vỏ trước khi in. Đầu trục ngoài để trống.
- V2-Saddle ×3 dùng hai đai qua bốn khe 6 × 4 mm và hai gờ dẫn. Ba lỗ Ø4,6 mm trên vòng chia Ø105,5 mm dùng thanh ren M4 xuyên cụm. Kiểm tra chiều dài, chỗ siết và độ nén. Bề mặt có gờ hai phía nên cần cân nhắc support khi slice.
- V2-TTsocket ×3 nối trục TT với Sun Ø12. Hốc chữ nhật 5,9 × 4,2 mm, ăn trục danh nghĩa 6 mm. In thử một chiếc để kiểm tra độ rơ. Đầu tròn Ø12,4 có lỗ mồi ngang Ø2,6 cho vít hãm, chưa tạo ren.
- V2-Bridge ×2 là vòng cách 17 mm giữa tầng đầu và tay đỡ ở vai, khuỷu. V2-Relay ×2 nối Carrier Ø16 với Sun Ø12 qua hai lỗ Ø16,4 và Ø12,4, có lỗ mồi cho vít hãm. Lắp khớp nối trước khi khép vòng cách. Khoảng cách hai mặt đầu vào là 61 mm.
- Chưa dựng đai, vít, ổ chịu tải ngoài, cơ cấu khóa trục cuối Ø16 với tay, encoder, dây hay lò xo trợ lực. Không dùng ma sát của lỗ trơn để truyền tải. Chưa có kết quả in, đo hoặc chạy điện.

## Kiểm tra sơ bộ vai

Khi duỗi ngang, tổng thể tích CAD của hai tay cùng cụm khuỷu (trừ motor) là 856,56 cm³. Giả sử mật độ hiệu dụng đồng nhất \(\rho=1\,\mathrm{g/cm^3}\), lấy tâm thể tích từng khối từ SolidCraft và khoảng cách ngang \(x_i\) tính từ vai. Độ lớn mô-men trọng lực \(g\sum_i \rho V_i x_i\approx1{,}47\,\mathrm{N\,m}\) với \(g=9{,}81\,\mathrm{m/s^2}\). Đây là kịch bản giả định, chưa tính động cơ khuỷu, phụ kiện và vật cầm.

Nếu lấy 800 gf·cm trên trang bán hàng, đầu ra lý tưởng là \(0{,}07845\times25\approx1{,}96\,\mathrm{N\,m}\). Chỉ riêng kịch bản trên đã cần hiệu suất tổng hai tầng khoảng 75% tại mô-men đó. Chưa biết đây có phải mô-men liên tục hay không. Cân từng cụm, đo mô-men theo tốc độ, kiểm tra độ rơ, bổ sung đối trọng hoặc trợ lực nếu thiếu dự phòng trước khi thử nâng.
