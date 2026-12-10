# RAM-R01 · Robotics & Applied Mathematics

Phòng nghiên cứu cá nhân về robot và toán ứng dụng. Nhánh đầu tiên khảo sát bộ giảm tốc bánh răng hành tinh và cụm truyền động khớp robot. Bản P0–P1 có engine Python, notebook nghiên cứu và Gearbox Lab chạy cục bộ.

## Chạy Gearbox Lab

Tại thư mục gốc repo, dùng Python 3.10+ và trình duyệt hiện đại. Runtime chỉ cần thư viện chuẩn Python. Node là tùy chọn khi kiểm tra cú pháp frontend.

```powershell
python --version
python -m gearbox.server
```

Mở [Gearbox Lab](http://127.0.0.1:8765/). Nếu cổng đang bận, chạy `python -m gearbox.server --port 8766` rồi mở cổng mới. Dừng server bằng Ctrl+C. Server bind vào `127.0.0.1` và phục vụ tài nguyên tại chỗ.

Cấu hình mẫu lấy Sun/Planet/Ring 18/27/72 răng, module 1 mm, 3 Planet, góc áp lực 20°, đầu vào 300 rpm và 0,2 N·m, hiệu suất giả định 0,9 mỗi tầng. Đổi số tầng rồi chọn **Tính kết quả**.

Khi đổi số răng Sun hoặc Planet, **Tự tính răng Ring** cập nhật Ring theo công thức đồng tâm. Bỏ chọn để nhập Ring tay. Nếu số Planet hiện tại không đạt kiểm tra lắp đều hoặc khe hở, chọn **Tính với … Planet** để áp dụng số lượng tương thích được gợi ý. Ví dụ, đổi Sun từ 18 lên 19 thì Ring thành 73. Với 3 Planet, tổng 92 chia còn dư 2. Chọn **Tính với 2 Planet** để tính cấu hình mới.

| Số tầng | Tỷ số tổng | Tốc độ đầu ra | Mômen ước tính | Hiệu suất giả định |
| --- | --- | --- | --- | --- |
| 1 | 5:1 | 60 rpm | 0,9 N·m | 90% |
| 2 | 25:1 | 12 rpm | 4,05 N·m | 81% |

Nhập rpm âm để đảo chiều hoặc 0 để kiểm tra trạng thái đứng yên. Chọn **Tải JSON** để lưu cấu hình, giả định mô hình, kết quả và cảnh báo. JSON dùng schema phiên bản 1 và có `data_class: "simulated"`.

## Tái lập phép tính

```powershell
python -m unittest discover -v
node --check apps/gearbox-lab/lab.js
```

Suite thực thi cả ba ô Python của [notebook](research/notebooks/planetary_kinematics.ipynb). Để chạy từng ô tương tác, mở notebook trong frontend Jupyter với kernel Python 3.10+ và chạy **Run All**. Kernel tìm root khi thư mục làm việc nằm trong repo.

## Tài liệu dự án

- [Đặc tả gốc](docs/RAM-R01_Claude_Handoff.md), [charter](docs/project-charter.md), [giả định và rủi ro](docs/assumptions.md) và [roadmap](ROADMAP.md).
- [Kiến trúc và ADR](docs/adr/0001-local-computation.md), [phương pháp nghiên cứu](docs/research-methodology.md) và [curriculum](docs/mathematics/curriculum.md).
- [Bài học động học, mômen và công suất](docs/mathematics/planetary-kinematics.md), [bằng chứng kiểm thử và bàn giao](docs/handoff.md).
- [Thiết kế khớp 01](docs/mechanics/joint-01.md) và [thiết bị, vật liệu, quy trình in](docs/mechanics/printing.md).
