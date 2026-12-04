# Day 20 – Đặng Anh Tuyền (B)

Thư mục `DangAnhTuyen_B` tổ chức theo thư mục chuẩn bị của annotator C. Ba XML kết quả nằm trong `submission/cvat_export/` ở repo gốc, bên ngoài thư mục cá nhân, giống cách lưu kết quả của C. Các XML được xuất trực tiếp từ CVAT sau khi B hoàn thiện, định dạng **CVAT for video 1.1**, mỗi task 50 frame (0–49), ảnh 1280 × 720.

## XML kết quả dùng để bàn giao

| Clip | Job | Tệp |
| --- | --- | --- |
| overlap | 31 | `submission/cvat_export/team_overlap_B.xml` |
| clip-b | 32 | `submission/cvat_export/team_clip-b_B.xml` |
| clip-b-03 | 33 | `submission/cvat_export/team_clip-b-03_B.xml` |

Các đường dẫn trong bảng tính từ repo gốc. Giữ nguyên hậu tố `_B` khi ghép với bài nhóm. Các XML giữ nguyên tọa độ, thuộc tính và ID track từ bản xuất mới nhất. Phần khai báo lớp không sử dụng đã được loại bỏ khỏi metadata để thống nhất với schema bốn lớp của B.

## Kiểm tra và xem lại

- Chạy `python check_B_exports.py` trong thư mục gói. Script chỉ kiểm cấu trúc XML; không thay việc kiểm nhãn, QA hay đo IAA.
- Mở XML bằng định dạng CVAT 1.1 nếu cần nhập lại. Video đúng tên clip, frame step 1, đủ 50 frame.
- `cvat-labels.json` và `submission/guideline_v0.md` trong phần nộp B dùng bốn lớp: `lane`, `road_curb`, `drivable`, `traffic_light`. Đây là phạm vi gán của B theo yêu cầu; không phải guideline v1 đã được coach duyệt.
- `round1/` chứa ba XML **nháp tham khảo**, chỉ có drivable. Không dùng chúng thay XML kết quả trong `submission/cvat_export/`.
- `download_B_clips.ps1` tải ba video tương ứng nếu cần xem lại. Video thô không nằm trong gói.

Đây là phần nhãn và tệp hỗ trợ của Đặng Anh Tuyền (B), không phải toàn bộ bài nộp nhóm. Các báo cáo IAA, QA, Form, guideline PDF v0/v1, team-gold và slide được nhóm tổng hợp riêng theo `SUBMISSION.md`. Không suy ra đã đạt QA chỉ từ việc script kiểm cấu trúc chạy thành công.
