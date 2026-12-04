# Day 20 – Lê Trung Tá (C): gói chuẩn bị, KHÔNG phải nhãn hoàn chỉnh

Giải nén vào thư mục repo gốc. Các tệp schema, guideline và 3 XML nháp được sao chép nguyên bản. Không ghi đè XML đã gán. Không nộp XML nháp dưới tên kết quả cuối.

1. Tải clip bằng PowerShell ở repo: `powershell -ExecutionPolicy Bypass -File .\download_C_clips.ps1`.
2. Tạo ba task video riêng trong CVAT, mỗi task 50 frame, frame step 1, schema `cvat-labels.json`. Làm overlap trước; nhập đúng pre-label chung nếu nhóm đã thống nhất.
3. Import CVAT 1.1: `round1/overlap-drivable.xml`, `round1/clip-a-02-drivable.xml`, `round1/clip-b-02-drivable.xml` tương ứng. Mỗi nháp chỉ có một track drivable.
4. Sửa drivable, gán các lớp còn lại theo guideline v0 và clip thực tế. Giữ bản overlap v0 độc lập. Ghi sửa track vào `round1/track_edits.csv` gốc của nhóm; ghi ca khó vào `submission/edge_cases.csv` gốc (không xóa dữ liệu của nhóm).
5. Export CVAT for video 1.1, giải nén XML vào `submission/cvat_export/`: `team_overlap_C.xml`, `team_clip-a-02_C.xml`, `team_clip-b-02_C.xml` (đổi team thành mã nhóm thật).
6. Chạy `python check_C_exports.py` từ repo. Đây chỉ là kiểm cấu trúc, không thay QA/IAA. Lưu riêng v0 trước khi sửa v1 và thống nhất tên v1 với nhóm.

Chưa có MP4 trong ZIP nguồn; không thể xác nhận vị trí/thuộc tính nhãn hoặc điền ca khó của C. Không tạo số liệu IAA hay quyết định coach giả.
