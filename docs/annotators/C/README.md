# Day 20 · Lê Trung Tá (C)

Tá dùng [schema CVAT chung](../../../cvat-labels.json) và [guideline v0 của nhóm](../../../submission/guideline_v0.md). Clip và ba XML nháp được lưu riêng. Ba XML kết quả nằm trong [submission/cvat_export](../../../submission/cvat_export/).

1. Mở các clip trong task CVAT tương ứng hoặc dùng bản video lưu riêng.
2. Tạo ba task video riêng trong CVAT theo schema chung, mỗi task 50 frame với frame step 1. Làm overlap trước. Nhập pre-label chung nếu nhóm đã thống nhất.
3. Nếu cần, nhập ba bản nháp `overlap-drivable.xml`, `clip-a-02-drivable.xml`, `clip-b-02-drivable.xml` bằng định dạng CVAT 1.1. Mỗi nháp chỉ có một track drivable.
4. Sửa drivable, gán các lớp còn lại theo guideline v0 và clip thực tế. Giữ bản overlap v0 độc lập. Ghi sửa track vào nhật ký của nhóm và ca khó vào `submission/edge_cases.csv`.
5. Export CVAT for video 1.1, giải nén XML vào `submission/cvat_export/`: `team_overlap_C.xml`, `team_clip-a-02_C.xml`, `team_clip-b-02_C.xml` (đổi team thành mã nhóm thật).
6. Từ thư mục gốc của repo, chạy `python docs/annotators/C/check_C_exports.py` để kiểm cấu trúc XML. Lưu riêng v0 trước khi sửa v1 và thống nhất tên v1 với nhóm.
