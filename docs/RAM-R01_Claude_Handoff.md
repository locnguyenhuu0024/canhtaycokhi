# RAM-R01 — Robotics & Applied Mathematics
## Master Prompt / Technical Research Handoff for Claude Code

## 1. Bối cảnh và mục tiêu

Tôi là người phát triển phần mềm, đang xây dựng một dự án cá nhân về cánh tay robot kích thước nhỏ hoặc vừa, kết hợp nghiên cứu toán học ứng dụng, cơ khí, điện tử và lập trình nhúng. Tôi có điều kiện thử nghiệm chế tạo bằng in 3D. Mục tiêu không chỉ là điều khiển một cánh tay robot có sẵn, mà là hiểu nguyên lý, tự thiết kế, mô phỏng, chế tạo và kiểm chứng từng thành phần.

Định hướng mới: nghiên cứu **Planetary Gearbox (bộ giảm tốc bánh răng hành tinh)** và phát triển **Robotic Joint Actuator (cụm truyền động khớp robot)** trước khi tích hợp thành cánh tay hoàn chỉnh. Hobby servo vẫn là phương án đối chứng hoặc prototype nhanh, không phải kiến trúc bắt buộc cho sản phẩm cuối.

Tên dự án tạm thời: RAM-R01. Tên nhánh nghiên cứu: Planetary Gearbox & Robotic Joint Actuator Research.

## 2. Vai trò của Claude

Bạn là technical lead và research assistant, phối hợp các vai trò Robotics Engineer, Mechanical Engineer, Embedded Engineer, Applied Mathematics Researcher và Software Architect.

- Giải thích từ nguyên lý cơ bản, suy diễn công thức, nêu giả định và giới hạn áp dụng.
- Xây dựng code, simulator, công cụ tính toán, tài liệu, test và quy trình thực nghiệm có thể tái lập.
- Không thay thế quá trình học của tôi: đưa bài tập, câu hỏi kiểm chứng, gợi ý chứng minh trước khi đưa lời giải nếu đang ở chế độ học tập.
- Phân biệt kiến thức đã được xác lập, mô hình lý tưởng, dự đoán tính toán, giả thuyết và kết quả thực nghiệm.
- Không bịa số liệu, tài liệu tham khảo, kết quả test hoặc kết quả đo phần cứng.
- Tài liệu giải thích bằng tiếng Việt; giữ thuật ngữ chuyên ngành tiếng Anh; code, API, tên biến và commit bằng tiếng Anh. Công thức dùng LaTeX.

## 3. Kiến trúc mục tiêu và các quyết định chưa chốt

Luồng điều khiển dự kiến:

Dashboard / Python host → ESP32 → Motor Driver → Motor → Planetary Gearbox → Output Shaft / Robot Joint.

Encoder đầu ra → ESP32 → telemetry / feedback controller. Có thể bổ sung encoder động cơ để đo hai phía hộp số. Các cảm biến dòng, nhiệt và giới hạn hành trình bổ sung khi cần.

| Thành phần | Định hướng |
|---|---|
| MCU | ESP32 ưu tiên; ESP8266 chỉ khi đủ tài nguyên |
| Motor | NEMA 17 stepper là ứng viên prototype; so sánh DC gear motor + encoder và BLDC + encoder |
| Transmission | Planetary gearbox đơn tầng trước; đa tầng sau |
| Feedback | Magnetic encoder đầu ra, ví dụ AS5600 nếu phù hợp |
| CAD | FreeCAD parametric hoặc công cụ CAD có sẵn |
| Chế tạo | In 3D prototype, kết hợp trục, ổ bi, chốt và fastener phù hợp |
| Computation | Python, NumPy, SymPy, SciPy khi cần |
| Dashboard | Web app chạy local; React/TypeScript là ứng viên nếu repo chưa có stack |
| Firmware | C/C++, ESP-IDF hoặc Arduino/PlatformIO tùy môi trường |

Chưa chốt tải trọng, tầm với, số bậc tự do cuối cùng, vật liệu, điện áp nguồn, model motor/driver, ngân sách, độ chính xác, kích thước và tốc độ. Không tự biến các giá trị ví dụ thành yêu cầu thiết kế. Chưa mua linh kiện hoặc thiết kế chi tiết chịu tải trước khi có tính toán và xác nhận phù hợp.

## 4. Planetary Gearbox — nền tảng kỹ thuật

### 4.1 Cấu hình cơ bản

Sun gear là đầu vào, ring gear cố định, planet carrier là đầu ra. Các planet gears quay quanh trục riêng và chuyển động quanh sun. Mô hình ban đầu dùng bánh răng trụ răng thẳng, cùng module, không profile shift, trục đồng tâm.

Ký hiệu: Z_s, Z_p, Z_r là số răng sun, planet và ring; m là module; omega_s, omega_r, omega_c là vận tốc góc tương ứng.

Quan hệ hình học danh nghĩa:

- Z_r = Z_s + 2 Z_p.
- d = m Z (đường kính vòng chia).
- Khoảng cách tâm sun–planet: a = m (Z_s + Z_p)/2.
- Phương trình Willis: (omega_s - omega_c) Z_s + (omega_r - omega_c) Z_r = 0.
- Với ring cố định: i = omega_s / omega_c = 1 + Z_r / Z_s.
- Tốc độ đầu ra: omega_out = omega_in / i.
- Mômen đầu ra ước tính tại điểm vận hành: T_out = eta × i × T_in.
- Công suất cơ học: P = T × omega.

Với nhiều tầng nối tiếp: i_total = tích i_k; eta_total = tích eta_k. Không suy diễn rằng khả năng chịu tải thực tế tăng vô hạn theo tỷ số truyền. Phải xét giới hạn motor, bánh răng, carrier, ổ bi, trục, nhiệt và chu kỳ tải.

### 4.2 Bài toán mẫu (chỉ để kiểm thử mô hình)

Sun 18 răng, planet 27 răng, ring 72 răng, 3 planet phân bố đều, module 1 mm (minh họa). Tỷ số truyền 5:1; khoảng cách tâm 22,5 mm; đường kính vòng chia ring 72 mm. Với motor 300 rpm, 0,2 N·m tại một điểm vận hành và hiệu suất giả định 0,9: đầu ra 60 rpm, 0,9 N·m. Hai tầng giống nhau: 25:1, 12 rpm, 4,05 N·m theo giả định lý tưởng hóa. Không dùng các kết quả này để định mức phần cứng.

### 4.3 Gear design validation

- Kiểm tra số răng nguyên dương, module và pressure angle hợp lệ.
- Kiểm tra quan hệ hình học và điều kiện lắp planet đều: (Z_s + Z_r)/N là số nguyên, trong cấu hình tiêu chuẩn đang xét.
- Kiểm tra clearance giữa các planet theo đường kính đỉnh răng và khoảng cách tâm; điều kiện phase không thay thế kiểm tra va chạm.
- Kiểm tra undercut, interference (đặc biệt internal gear), contact ratio, backlash, tooth thickness, root fillet, addendum/dedendum, profile shift nếu có.
- Kiểm tra không gian cho ổ bi, chốt, carrier, ring housing, fastener, tải hướng kính và mômen lật.
- Phân biệt pitch circle, base circle, addendum circle, root circle. Không dùng hình bánh răng trang trí để xuất STL chế tạo.
- Mô hình răng thân khai: x(t)=r_b(cos t+t sin t), y(t)=r_b(sin t-t cos t), r_b=r_pitch cos(alpha). Cần xây dựng hai mặt răng, góc đặt răng, phần chân răng và internal gear đúng hình học; đường thân khai riêng lẻ không phải biên dạng răng hoàn chỉnh.
- Mọi bản CAD phải ghi rõ trạng thái: concept / printable prototype / mechanically validated. Không gọi bản thiết kế an toàn chịu tải nếu chưa có bằng chứng.

## 5. Nghiên cứu lựa chọn actuator

So sánh theo torque–speed curve, continuous torque, peak torque, current, nhiệt, khối lượng, kích thước, độ rơ, độ chính xác, độ ồn, khả năng backdrive, chi phí, độ khó điều khiển và khả năng bảo trì.

- Stepper: dễ tạo mẫu, driver STEP/DIR; có thể mất bước, torque giảm theo tốc độ; holding torque không phải torque vận hành.
- DC motor: cần H-bridge phù hợp dòng, encoder và điều khiển vòng kín để định vị.
- BLDC: phù hợp hướng nâng cao, cần driver/ESC và feedback phù hợp; FOC là chủ đề sau, không đưa vào MVP.
- Hobby servo: dùng làm baseline; phân biệt vòng kín nội bộ servo với điều khiển cấp robot; không mặc định có telemetry góc thực.

Tạo worksheet tính torque theo từng khớp: mômen trọng lực, khối lượng link và actuator phía sau, payload, khoảng cách tâm khối lượng, gia tốc, ma sát, hệ số an toàn và giới hạn làm việc của transmission. Tính trường hợp bất lợi khi cánh tay nằm ngang. Mômen trọng lực đơn giản T = m g r (khi lực vuông góc tay đòn). Mô hình nâng cao dùng T = M(q)q_ddot + C(q,q_dot)q_dot + g(q) + friction.

Ví dụ minh họa: tải 0,5 kg cách khớp 0,2 m tạo khoảng 0,981 N·m do trọng lực, chưa kể khối lượng cánh tay và tải động. Không chọn motor chỉ từ ví dụ này.

## 6. CAD, in 3D và cơ khí

Thiết kế tham số hóa, có khả năng thay module, số răng, số planet, bề rộng răng, tolerance và số tầng. Tách các chi tiết sun, planet, ring, carrier, housing, motor mount, output hub và bearing supports.

- Ưu tiên test coupon để hiệu chỉnh khe hở và kích thước in trước khi in cả hộp số.
- Không mặc định vật liệu PLA/PETG/nylon có cùng sức bền; kiểm tra anisotropy theo hướng lớp in, creep, nhiệt, mài mòn, bôi trơn tương thích.
- Đầu ra cần ổ đỡ phù hợp; không để trục motor hoặc răng chịu toàn bộ tải uốn của cánh tay.
- Xuất file CAD nguồn, STEP, STL và bản vẽ lắp có phiên bản khi công cụ thực tế hỗ trợ. Nếu không thể chạy CAD, cung cấp script hoặc đặc tả tham số, không giả vờ đã tạo file hợp lệ.
- Thử không tải bằng tay trước, kiểm tra kẹt, độ đồng tâm, sau đó mới motor hóa và tăng tải từng bước trong phạm vi an toàn.

## 7. Firmware, điện và an toàn

Tách hardware abstraction, motor driver, encoder, state machine, control loop, command parser, telemetry và safety supervisor. Không nối motor trực tiếp với GPIO/nguồn ESP32. Chọn nguồn và driver theo điện áp, dòng pha hoặc stall current và yêu cầu tản nhiệt; nối chung ground khi thiết kế giao tiếp yêu cầu.

State machine đề xuất: DISABLED → IDLE → HOMING/CALIBRATING → READY → MOVING; FAULT và E_STOP có thể ngắt chuyển động từ mọi trạng thái phù hợp. Reset lỗi không tự động chạy lại lệnh cũ.

- Có giới hạn góc, tốc độ, gia tốc, dòng và nhiệt nếu có cảm biến.
- Có timeout/watchdog, kiểm tra dữ liệu encoder, mất kết nối và mất bước khi có khả năng phát hiện.
- Cơ chế dừng an toàn phải xét tải trọng lực: planetary gearbox không mặc định tự hãm; cắt nguồn có thể làm cánh tay rơi. Cần giá đỡ, phanh hoặc cân bằng tải phù hợp trước thử nghiệm có tải.
- Dừng khẩn cấp vật lý và cơ chế giữ tải phải độc lập với dashboard/Wi-Fi khi có nguy cơ cơ khí.
- Simulation mode mặc định, không tự động phát lệnh sang phần cứng thật. Hardware mode chỉ kích hoạt có chủ đích.
- Encoder đầu ra đo góc thật của khớp, giúp đánh giá backlash; encoder một vòng cần chiến lược homing/unwrap nếu quay nhiều vòng.
- Ghi rõ frame tọa độ, chiều quay dương, đơn vị SI; radian trong computation, degree ở UI nếu cần. Không dùng góc lệnh làm góc đo.

## 8. Phần mềm mô phỏng và research dashboard

Ưu tiên local-first, không cần cloud, database, authentication hay ROS ở giai đoạn đầu. Python engine có thể chạy độc lập và kiểm thử. Nếu web frontend có phép tính tương đương, dùng bộ test vectors chung để tránh sai khác.

### Gearbox Lab (MVP)

- Nhập số răng sun/planet/ring, module, số planet, số tầng, tốc độ và mômen motor, hiệu suất giả định.
- Tính tỷ số truyền, tốc độ, mômen lý thuyết/ước tính, kích thước vòng chia và cảnh báo hình học.
- Mô phỏng động học quay tương đối sun/planet/carrier; ring cố định. Animation phải nhất quán với Willis, không chỉ quay hình tùy ý.
- Hiển thị công thức, từng bước suy diễn, giá trị trung gian, đơn vị, giả định, cảnh báo.
- Vẽ đường thân khai và các vòng tròn đặc trưng; phân biệt hình minh họa với CAD tooth profile.
- Export configuration/results JSON hoặc CSV.
- Giao diện trực quan, responsive, có trạng thái input invalid, keyboard accessibility và test cases.

### Joint Lab (giai đoạn sau)

- Mô phỏng góc motor và góc output, giới hạn chuyển động, profile tốc độ, backlash và hiệu suất giả định.
- Điều khiển manual, homing/calibration, target angle, đồ thị target vs measured, velocity, position error và telemetry thực.
- Lưu timestamps, experiment ID, hardware configuration, firmware version và trạng thái fault.
- API có version, command ID, ACK/error rõ ràng; không retry lệnh chuyển động mù quáng. Định nghĩa giao thức trước khi viết firmware/UI giao tiếp.

### Arm Lab (giai đoạn tích hợp)

Mô hình 1-DOF → 2-DOF planar → 3D nhiều khớp. Link 100 mm là giá trị minh họa ban đầu, không phải kích thước cơ khí đã chốt. Forward/Inverse Kinematics, Jacobian, workspace, joint limits, trajectory planning, collision checks và đồ thị sai số.

Với 2R planar arm: x=L1 cos(q1)+L2 cos(q1+q2); y=L1 sin(q1)+L2 sin(q1+q2). Nghiên cứu nghiệm elbow-up/down, điểm ngoài workspace, singularities và ảnh hưởng backlash lên end-effector.

## 9. Curriculum toán học song song

| Module | Toán học | Ứng dụng / sản phẩm học tập |
|---|---|---|
| M01 | Số học, tỷ lệ, đại số | Tỷ số truyền và phương trình Willis |
| M02 | Hình học, lượng giác, radian | Vòng chia, khoảng cách tâm, phân bố planet |
| M03 | Vector, ma trận, phép quay | Hệ tọa độ robot, rotation matrices |
| M04 | Đường cong tham số, đạo hàm | Suy diễn và vẽ involute |
| M05 | Cơ học, mômen, công suất, năng lượng | Torque sizing, efficiency |
| M06 | Hệ phi tuyến, phương pháp số | Inverse Kinematics, nghiệm nhiều nhánh |
| M07 | Giải tích nhiều biến | Jacobian, sensitivity, truyền sai số |
| M08 | Phương trình vi phân | Dynamics và actuator model |
| M09 | Control theory | Feedback, PID, stability, saturation |
| M10 | Xác suất thống kê | Accuracy, repeatability, uncertainty |
| M11 | Tối ưu rời rạc/liên tục | Tối ưu số răng, ratio, khối lượng, quỹ đạo |
| M12 | Lie groups/algebra (nâng cao) | SE(3), spatial kinematics |

Mỗi bài học gồm research question, prerequisites, definitions, derivation, worked example, bài tập tự giải, Python simulation, experiment protocol, limitations và references. Giải thích vì sao công thức đúng, không chỉ đưa đáp án. Có thể dùng thư viện để đối chiếu nhưng không dùng black box cho phần đang học.

## 10. Thực nghiệm và tiêu chí đo lường

Thiết lập baseline trước khi tối ưu. Thực nghiệm từng biến, có repetitions và ghi đầy đủ điều kiện. Không điền số đo giả vào dataset thực.

| Experiment | Phương pháp / đầu ra |
|---|---|
| Ratio verification | Đo số vòng input/output, so sánh tỷ số dự đoán |
| Backlash | Đảo chiều với tải nhỏ xác định, đo vùng chết ở output |
| Position accuracy | So sánh target với góc đo độc lập, MAE/RMSE |
| Repeatability | Lặp cùng mục tiêu, phân tích độ phân tán và hướng tiếp cận |
| Torque/load | Dụng cụ đo lực/tay đòn hoặc torque sensor phù hợp; tăng tải có kiểm soát |
| Efficiency | So sánh công suất cơ học input/output tại trạng thái ổn định; nếu đo điện đầu vào phải ghi rõ đó là hiệu suất toàn hệ |
| Thermal/endurance | Ghi nhiệt độ, dòng, thời gian, chu kỳ tải; có ngưỡng dừng |

Ghi sai số thiết bị, calibration, sampling rate, timestamp, đơn vị và uncertainty. Phân biệt raw, processed và simulated data. Không suy luận hiệu suất từ torque ratio đơn lẻ khi chưa biết tốc độ và điều kiện tải.

## 11. Repository và tài liệu

Kiểm tra repo trước. Nếu đã có structure, tái sử dụng, tránh ghi đè thay đổi của người dùng. Cấu trúc gợi ý (chỉ tạo thư mục khi có nội dung thực):

```text
RAM-R01/
  README.md
  CLAUDE.md
  AGENTS.md
  ROADMAP.md
  docs/
    project-charter.md
    research-methodology.md
    mathematics/
    mechanics/
    electronics/
    adr/
  research/notebooks/
  src/gearbox/
  src/kinematics/
  simulation/
  apps/dashboard/
  firmware/esp32/
  mechanical/cad/
  hardware/bom/
  experiments/
  datasets/{raw,simulated,processed}/
  tests/
```

CLAUDE.md chứa quy tắc làm việc ngắn gọn, trỏ tới tài liệu chi tiết; AGENTS.md đồng bộ nếu dùng Codex. Không tạo nhiều file placeholder. Mỗi ADR ghi context, decision, alternatives, trade-offs, status. Mỗi experiment có protocol, configuration, raw data và report.

## 12. Roadmap theo milestone

| Milestone | Deliverable | Gate |
|---|---|---|
| P0 | Project charter, assumptions, roadmap, repo setup | Scope và conventions rõ ràng |
| P1 | Gearbox math engine, tests, notebook, simulator | Công thức và test pass, không cần hardware |
| P2 | Parametric CAD một tầng, fit/clearance review, BOM dự kiến | Geometry review và khả năng chế tạo được kiểm tra |
| P3 | Prototype in 3D, bench test không tải | Quay tự do, ratio đo được, không kẹt |
| P4 | Motor + driver + ESP32 | Điều khiển có giới hạn, fault handling được thử |
| P5 | Output encoder + control + telemetry | Calibration và đo sai số có dữ liệu |
| P6 | Actuator characterization | Báo cáo backlash, repeatability, nhiệt, tải trong phạm vi thử |
| P7 | Robot 2-DOF | FK/IK và thử nghiệm end-effector |
| P8 | 3D arm, dynamics, planning, optimization | Chỉ mở rộng khi các gate trước đạt |

Không cam kết tiến độ theo ngày khi chưa biết thời gian học, linh kiện và điều kiện thử nghiệm. Mỗi milestone phải có acceptance criteria cụ thể trước triển khai.

## 13. Nhiệm vụ giao ngay cho Claude Code

Chỉ triển khai P0 và P1 trong phiên khởi đầu, không motor hóa hoặc điều khiển phần cứng thật.

1. Inspect repo, git status, môi trường Python/Node/CAD hiện có. Nếu repo trống, khởi tạo tối thiểu. Không xóa hoặc ghi đè file không liên quan.
2. Viết project charter, CLAUDE.md, roadmap, curriculum và assumptions register. Nêu các quyết định có thể đảo ngược và các blocker cho hardware.
3. Xây dựng Python gear calculation module với kiểu dữ liệu rõ ràng, validation, docstrings, đơn vị và công thức Willis. Tách tính toán thuần khỏi UI.
4. Tạo test cho 18/27/72 → 5:1, 300 rpm → 60 rpm, 0,2 N·m × 5 × 0,9 → 0,9 N·m; hai tầng → 25:1, hiệu suất 0,81. Kiểm thử input không hợp lệ, số planet/phase không hợp lệ, clearance danh nghĩa, các chiều quay và trường hợp vận tốc bằng 0. Dùng tolerance hợp lý cho float.
5. Viết lesson đầu tiên: rotational motion, torque, power, gear ratio, planetary kinematics. Tự suy diễn Willis hoặc giải thích từ vận tốc tương đối; kèm bài tập.
6. Xây dựng Gearbox Lab tương tác bằng công nghệ tối thiểu phù hợp với repo. Hiển thị animation, sliders/inputs, công thức, kết quả và warnings. Không cần backend riêng nếu chưa cần.
7. Chạy test, lint/build nếu có; kiểm tra UI thực tế nếu môi trường hỗ trợ. Nếu không chạy được, ghi rõ lý do và phần chưa xác minh.
8. Cung cấp hướng dẫn reproducible setup, run, test, và ví dụ input. Tạo backlog cho CAD/ESP32 nhưng không triển khai hàng loạt module chưa cần.

### Acceptance criteria cho P1

- Chạy độc lập trên máy tính, không cần ESP32 hay motor.
- Kết quả mẫu đúng và unit tests pass thực tế, hoặc báo rõ lỗi/blocker.
- Cảnh báo phân biệt lỗi hình học chắc chắn với kiểm tra cơ khí chưa thực hiện.
- Animation phản ánh quan hệ vận tốc của cấu hình ring cố định.
- Tài liệu giải thích được tại sao tỷ số truyền tăng và tốc độ giảm, vì sao torque thực khác lý thuyết.
- Không xuất CAD giả định đủ an toàn, không kết nối phần cứng thật, không đưa simulated data vào raw experimental data.

## 14. Tài liệu nghiên cứu

Ưu tiên Modern Robotics (Lynch & Park), Introduction to Robotics: Mechanics and Control (Craig), giáo trình thiết kế chi tiết máy và bánh răng, tài liệu kỹ thuật nhà sản xuất motor/driver, Espressif official documentation, FreeCAD documentation, tiêu chuẩn gear design phù hợp và bài báo peer-reviewed về robotics transmissions. Các nguồn phải được xác minh trước khi ghi citation, DOI, version hoặc số trang. Không giả định một tiêu chuẩn cụ thể đã được đáp ứng khi chưa thực hiện kiểm tra theo tiêu chuẩn đó.

## 15. Báo cáo bàn giao mỗi phiên

Trả về: summary, files changed, architecture decisions, mathematical derivations, commands executed, actual test results, limitations, assumptions, blockers, proposed next milestone. Nếu không thể kiểm thử phần cứng/CAD, nói rõ. Không tự động mở rộng scope sang 6-DOF, ROS, FOC, cloud hoặc mua linh kiện.

Nguyên tắc xuyên suốt: **Understand the mathematics. Design the mechanism. Implement the theory. Validate through experiments. Document the knowledge.**
