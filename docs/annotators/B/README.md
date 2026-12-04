# Day 20 – Đặng Anh Tuyền (B)

Ba XML kết quả của B nằm trong [submission/cvat_export](../../../submission/cvat_export/). Các XML được xuất trực tiếp từ CVAT sau khi B hoàn thiện, định dạng **CVAT for video 1.1**, mỗi task 50 frame (0–49), ảnh 1280 × 720.

## XML kết quả dùng để bàn giao

| Clip | Job | Tệp |
| --- | --- | --- |
| overlap | 31 | `submission/cvat_export/team_overlap_B.xml` |
| clip-b | 32 | `submission/cvat_export/team_clip-b_B.xml` |
| clip-b-03 | 33 | `submission/cvat_export/team_clip-b-03_B.xml` |

Các đường dẫn trong bảng tính từ thư mục gói nộp. Giữ nguyên hậu tố `_B` khi ghép với bài nhóm. Các XML giữ nguyên tọa độ, thuộc tính và ID track từ bản xuất mới nhất. Phần khai báo lớp không sử dụng đã được loại bỏ khỏi metadata để thống nhất với schema bốn lớp của B.

## Kiểm tra và xem lại

- Từ thư mục gốc của repo, chạy `python docs/annotators/B/check_B_exports.py` để kiểm cấu trúc XML. Việc kiểm nhãn, QA và đo IAA thực hiện riêng.
- Mở XML bằng định dạng CVAT 1.1 nếu cần nhập lại. Video đúng tên clip, frame step 1, đủ 50 frame.
- [Schema CVAT](cvat-labels.json) và [guideline v0 của B](guideline_v0.md) dùng bốn lớp `lane`, `road_curb`, `drivable` và `traffic_light`.
- Ba XML **nháp tham khảo** chỉ có `drivable` và được lưu riêng. Khi xem lại, mở clip trong job CVAT tương ứng.

Các báo cáo IAA, QA, Form, guideline PDF v0/v1, team-gold và slide được nhóm tổng hợp theo [hướng dẫn nộp bài](../../../SUBMISSION.md).
