# Day 20 – Lê Trung Tá (C): gói chuẩn bị, KHÔNG phải nhãn hoàn chỉnh

Schema và guideline nằm trong thư mục này. Clip và ba XML nháp được lưu riêng. Dùng XML đã gán khi đóng gói kết quả.

1. Mở các clip trong task CVAT tương ứng hoặc dùng bản video lưu riêng.
2. Tạo ba task video riêng trong CVAT, mỗi task 50 frame, frame step 1, schema `cvat-labels.json`. Làm overlap trước; nhập đúng pre-label chung nếu nhóm đã thống nhất.
3. Nếu cần, nhập ba bản nháp `overlap-drivable.xml`, `clip-a-02-drivable.xml`, `clip-b-02-drivable.xml` bằng định dạng CVAT 1.1. Mỗi nháp chỉ có một track drivable.
4. Sửa drivable, gán các lớp còn lại theo guideline v0 và clip thực tế. Giữ bản overlap v0 độc lập. Ghi sửa track vào nhật ký của nhóm và ca khó vào `submission/edge_cases.csv`.
5. Export CVAT for video 1.1, giải nén XML vào `submission/cvat_export/`: `team_overlap_C.xml`, `team_clip-a-02_C.xml`, `team_clip-b-02_C.xml` (đổi team thành mã nhóm thật).
6. Chạy `python check_C_exports.py` từ repo. Đây chỉ là kiểm cấu trúc, không thay QA/IAA. Lưu riêng v0 trước khi sửa v1 và thống nhất tên v1 với nhóm.
