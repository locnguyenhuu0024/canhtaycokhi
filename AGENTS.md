# RAM-R01 · Hướng dẫn cho coding agent

- Đọc [đặc tả gốc](docs/RAM-R01_Claude_Handoff.md), [roadmap](ROADMAP.md) và [nhật ký bàn giao](docs/handoff.md) trước khi đổi phạm vi. Đặc tả dùng chung cho Codex và Claude Code.
- Phạm vi hiện tại gồm P0 và P1. Bắt đầu P2 khi người dùng yêu cầu và gate tương ứng đã được xem xét.
- Viết giải thích và tài liệu nghiên cứu bằng tiếng Việt. Dùng tiếng Anh cho code, test, API, tên kỹ thuật và commit. Dùng LaTeX trong tài liệu toán.
- Suy diễn từ nguyên lý, ghi quy ước dấu, đơn vị, giả định và giới hạn. Phân biệt mô hình, dự đoán, giả thuyết và số đo. Chỉ trích dẫn nguồn đã xác minh.
- Giữ engine toán thuần trong `gearbox/model.py`. Giao diện nhận kết quả từ engine qua adapter Python. Cập nhật tests khi thay đổi công thức, miền hiệu lực hoặc cấu trúc xuất JSON.
- Giữ chế độ mô phỏng local-first. Việc chế tạo, chọn cấu hình phần cứng hoặc chạy thiết bị thật cần đúng milestone, tính toán và xác nhận phù hợp.
- Dùng SolidCraft MCP để xem, tạo, chỉnh, lưu và xuất CAD. Kiểm tra phiên và tài liệu đang mở qua `inspect_design` trước khi chỉnh, rồi kiểm tra lại hình học qua MCP sau khi lưu. Xem [quy trình SolidCraft](docs/mechanics/printing.md#thao-tác-solidcraft-qua-mcp).
- Bảo toàn thay đổi sẵn có. Chạy `python -m unittest discover -v` tại gốc. Khi sửa UI, chạy `node --check apps/gearbox-lab/lab.js` và thử trình duyệt nếu có. Cập nhật `docs/handoff.md` với lệnh, kết quả thực tế, giới hạn và bước tiếp theo.
