# Bài 01 · Chuyển động quay, mômen và tỷ số hành tinh

**Câu hỏi nghiên cứu** Vì sao Carrier quay chậm hơn Sun khi Ring cố định, và vì sao tỷ số truyền chưa đủ để suy ra mômen thực?

**Kiến thức tiên quyết** Tỷ lệ, đại số, đường tròn, lượng giác, radian và dấu vận tốc. Bài này nối M01, M02, M04 và M05 của [curriculum](curriculum.md).

## Suy diễn từ vòng chia

Gọi $Z_s, Z_p, Z_r$ là số răng, $m$ là module, $r_j=mZ_j/2$ là bán kính vòng chia. Hai bánh ngoài Sun và Planet có khoảng cách tâm $a=r_s+r_p$. Planet ăn khớp trong với Ring nên cùng khoảng cách đó bằng $r_r-r_p$. Suy ra $r_r=r_s+2r_p$, hay $Z_r=Z_s+2Z_p$.

Xét trong hệ quay cùng Carrier. Các trục Planet đứng yên trong hệ này. Vận tốc quay tương đối của mỗi bánh là $\omega'_j=\omega_j-\omega_c$. Tại các vòng chia, hai vận tốc tiếp tuyến ở cùng vị trí ăn khớp bằng nhau. Cặp ngoài Sun–Planet quay trái dấu trong hệ Carrier, còn cặp trong Planet–Ring cùng dấu.

$$
r_s\omega'_s=-r_p\omega'_p,\qquad r_p\omega'_p=r_r\omega'_r.
$$

Khử $\omega'_p$ và thay $r_j=mZ_j/2$ thu được phương trình Willis.

$$
(\omega_s-\omega_c)Z_s+(\omega_r-\omega_c)Z_r=0.
$$

Do đó $\omega_c=(Z_s\omega_s+Z_r\omega_r)/(Z_s+Z_r)$. Với Ring cố định, $\omega_c=\omega_sZ_s/(Z_s+Z_r)$ và $i=1+Z_r/Z_s>1$. Carrier cùng chiều với Sun, và tốc độ nhỏ hơn theo hệ số $1/i$. Tốc độ tự quay tuyệt đối của Planet là $\omega_p=\omega_c-(\omega_s-\omega_c)Z_s/Z_p$. Khi cả đầu vào và Ring đứng yên, mọi vận tốc góc đều bằng 0. Tỷ số $i$ khi đó vẫn là hằng số hình học của mô hình.

## Lắp đều và khe hở

Với bước góc $\Delta=2\pi/N$, việc chuyển sang vị trí kế tiếp quanh Carrier làm thay đổi tương quan lắp Sun–Ring theo $(Z_s+Z_r)\Delta$ radian pha răng. Một chu kỳ pha tương ứng $2\pi$, nên $(Z_s+Z_r)/N$ phải nguyên để các Planet giống nhau lắp ở các vị trí đều. Hai tâm kề cách nhau $2a\sin(\pi/N)$. Điều kiện bao đỉnh đòi khoảng cách này lớn hơn $m(Z_p+2)$ khi dùng addendum $m$ cho bánh ngoài. Điều kiện pha và điều kiện khe hở kiểm tra hai đại lượng độc lập. [Jönköping University, Applied Mechanics — Planetary gears](https://mechanics.ju.se/MachineElements/planetary-gears.html).

## Mômen và công suất

Mômen lực là $\boldsymbol{\tau}=\mathbf r\times\mathbf F$. Tại điểm làm việc ổn định, công suất cơ học tức thời dọc trục là $P=T\omega$ nếu $T$ có dấu theo chiều quay dương. Lab báo độ lớn công suất vòng truyền tiến, $P=|T|\,|\omega|$. Đổi rpm thành rad/s bằng $\omega=2\pi n/60$.

Ở tốc độ khác 0, $P_{out}=\eta P_{in}$ và $|\omega_{out}|=|\omega_{in}|/i$. Thay vào cho $|T_{out}|=\eta i |T_{in}|$. Với $n$ tầng giống nhau, tỷ số tổng là $i^n$, hiệu suất giả định tổng là $\eta^n$. Mômen lý tưởng ứng với $\eta=1$. Mômen thực còn phụ thuộc hiệu suất tại điểm vận hành, giới hạn motor, tiếp xúc răng, trục, ổ bi, phân tải và nhiệt. Khi $\omega=0$ thì công suất quay bằng 0, phép chia để suy mômen từ công suất mất hiệu lực.

## Đường thân khai

Với $\alpha$ là góc áp lực, $r_b=r_s\cos\alpha$ là bán kính cơ sở. Khi tháo một sợi dây căng khỏi vòng cơ sở qua góc $t$, điểm tiếp tuyến là $r_b(\cos t,\sin t)$. Đoạn dây thẳng dài $r_bt$ hướng theo $(\sin t,-\cos t)$. Cộng hai vector được

$$
x=r_b(\cos t+t\sin t),\qquad y=r_b(\sin t-t\cos t).
$$

Hai vector vuông góc nên $\sqrt{x^2+y^2}=r_b\sqrt{1+t^2}$. Đặt bán kính bằng $r_a=r_s+m$ cho điểm cuối đoạn vẽ, $t_{\max}=\sqrt{(r_a/r_b)^2-1}$. Vòng chân bánh ngoài danh nghĩa ở $r_s-1{,}25m$. Biên dạng răng dùng cho CAD còn cần đặt pha hai mặt răng, nối chân răng và xử lý răng trong. [KHK, Internal Gears — Technical Information](https://khkgears.net/pdf/2025/internal-gears.pdf).

## Ví dụ tính và bài tập

Với $Z_s=18$, $Z_p=27$, $Z_r=72$, $N=3$ và $m=1$ mm, ta có $a=22{,}5$ mm, $d_r=72$ mm, phase $(18+72)/3=30$ và khoảng hở $45\sin(\pi/3)-29\approx9{,}971$ mm. Carrier quay 60 rpm, Planet quay −100 rpm khi Sun quay 300 rpm. Với mômen đầu vào 0,2 N·m và $\eta=0{,}9$, mômen lý tưởng là 1 N·m, ước tính là 0,9 N·m. $P_{in}=2\pi$ W và $P_{out}=0{,}9(2\pi)$ W. Hai tầng cho 25:1, 12 rpm, 4,05 N·m và hiệu suất giả định 0,81.

1. Đổi Sun sang −300 rpm. Hãy tìm dấu của từng phần tử trước khi tính số. Gợi ý dùng hệ Carrier.
2. Giữ số răng và cho $N=6$. Tự kiểm tra điều kiện phase trước rồi dựng dây cung. Giải thích vì sao đạt phép kiểm tra đầu tiên chưa đủ.
3. Cho Ring và Sun quay cùng tốc độ. Tìm tốc độ của Carrier và Planet. Gợi ý đặt hai đầu vào bằng nhau trong phương trình Willis.
4. Cho nửa module nhưng giữ số răng. Chỉ ra đại lượng nào đổi theo tỷ lệ và đại lượng nào giữ nguyên.
5. Tính mômen trọng lực của payload 0,5 kg ở tay đòn ngang 0,2 m với $g=9{,}81$ m/s². Liệt kê các hạng còn thiếu để sizing một khớp thật.

Chạy [notebook mô phỏng Python](../../research/notebooks/planetary_kinematics.ipynb) để kiểm tra hai tầng, ba phương trình vận tốc, clearance và các điểm đầu/cuối involute.

## Protocol dự kiến · Kiểm chứng tỷ số bằng tay ở P3

Sau review lắp ráp, cố định Ring và đặt dấu ở input/output. Đo và ghi độ phân giải của phép đo góc. Quay chậm bằng tay qua nhiều vòng Sun, lấy góc đầu/cuối và tính $i_{đo}=\Delta\theta_s/\Delta\theta_c$. Lặp theo hai hướng với cùng cách lấy mốc; ghi độ rơ trước khi lấy số và ghi mọi lần kẹt. So sánh tỷ số đo với dự đoán bằng chênh lệch tương đối và khoảng không đảm bảo. Quy định số vòng, repetitions và ngưỡng sai lệch theo dụng cụ trên protocol bench trước khi đo. Dữ liệu hiện tại gồm các giá trị mô hình ở trên.
