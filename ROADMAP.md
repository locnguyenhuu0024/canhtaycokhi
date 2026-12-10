# Roadmap RAM-R01

| Pha | Deliverable | Điều kiện nghiệm thu |
| --- | --- | --- |
| P0 | Repo, charter, quy ước, assumptions, ADR, curriculum | Agent mới xác định được mục tiêu, phạm vi, cách chạy và các đầu vào chưa quyết định. |
| P1 | Engine Python, test toán, notebook và Gearbox Lab | Mẫu 5:1 và 25:1 tái lập được; logic hình học, dấu và công suất qua test; animation và xuất dữ liệu có đường chạy cục bộ. |
| P2 | Worksheet tải khớp, CAD tham số một tầng, review fit và BOM dự kiến | Chốt load case và mục tiêu thử; kiểm tra undercut, internal interference, contact ratio, backlash, chân răng, dung sai và không gian lắp. Ghi trạng thái concept hoặc printable prototype và nguồn tạo hình. |
| P3 | Coupon, prototype in 3D và bench test bằng tay | Ghi fit và phép đo tỷ số sẵn protocol. Quay tự do ở cả hai chiều trong phạm vi thử không tải và ghi nhận mọi điểm kẹt. |
| P4 | Motor, driver, ESP32 và giới hạn vận hành | Đối chiếu torque–speed và nguồn theo tải; kiểm tra timeout, fault, E-stop và giữ tải trước thử có tải. |
| P5 | Output encoder, homing, vòng kín và telemetry | Chạy calibration/xử lý wrap, phân biệt góc đặt/góc đo, ghi dữ liệu và thử mất feedback, trạng thái fault. |
| P6 | Báo cáo đặc tính actuator | Có protocol, data và uncertainty cho backlash, accuracy/repeatability, nhiệt, tải và hiệu suất trong miền thử. |
| P7 | Tay máy phẳng 2R | Chạy FK/IK, kiểm tra hai nhánh nghiệm, singularity và workspace; đối chiếu end-effector với số đo. |
| P8 | 3D nhiều khớp, dynamics, planning, optimization | Chỉ mở khi các gate trước đạt và có mục tiêu tích hợp cụ thể. |

## Trạng thái ngày 10/12/2026

P0 và P1 đã hoàn thành theo [kết quả bàn giao](docs/handoff.md). P2 đang triển khai với [khớp hành tinh số 01](docs/mechanics/joint-01.md), bản thử lắp và quay tay một tầng. Bộ công cụ CAD và in được ghi trong [quy trình chế tạo](docs/mechanics/printing.md).

P2 cần xác nhận tải, tầm với, kích thước tích hợp, tốc độ và chu kỳ làm việc trước khi chốt thiết kế chịu tải hoặc BOM cuối. P3 dùng coupon để đo fit trên máy thực, sau đó lắp bộ mẫu và kiểm tra kẹt, tỷ số truyền và độ rơ.
