# Day 20 · Xưởng nhãn video Road/SVM

**K5 L2–L3 · Bài nhóm 4 người · 210 phút · 100 điểm**

Nhóm xây quy trình gán nhãn video Road/SVM trên CVAT, đo đồng thuận trước và sau khi cập nhật guideline, rồi kiểm mẫu để quyết định Release, Hold hoặc Rework.

## Thành viên nhóm

| Mã | Họ và tên | Vai trò |
| --- | --- | --- |
| A | Nguyễn Cao Ngọc Đức (`2A202603178`, L2) | Nhóm trưởng, annotator, phụ trách guideline và gói nộp |
| B | Đặng Anh Tuyền | Annotator, tổng hợp pre-label và số liệu đồng thuận |
| C | Lê Trung Tá | Annotator, đối chiếu các ca khó |
| D | Trần Thọ Lâm | báo cáo |

## 1. Chuẩn bị

- Dùng video trong task CVAT đã được phân công. Xem [mốc cắt và nguồn video](docs/video-sources.md).
- Đọc [guideline v0](submission/guideline_v0.md). Khi tạo project hoặc task mới trên CVAT, mở **Labels → Raw**, dán [cvat-labels.json](cvat-labels.json) rồi bấm **Done**. Nếu project đã có bộ nhãn, dùng schema của project.
- Mỗi task dùng một video, đặt **Frame step = 1** và kiểm tra đủ 50 frame. Chuẩn bị Form đề xuất, Sheet lớp và guideline Road v2.0 do coach cung cấp.

## 2. Làm bài

| Mốc trong đề | Kết quả cần có |
| --- | --- |
| 09:30–10:00 | Nhận clip, quyền CVAT, Road v2.0 và Sheet/Form lớp. Chốt 4–5 lớp theo clip thật, viết v0 một trang, gán thử 3 frame và ghi ít nhất 3 ca pilot. |
| 10:00–10:20 | Chạy một model hoặc dùng phương án dự phòng của coach trên một clip. Nhập CVAT, review 10 track đầu, ghi 3 điểm bỏ sót, ID switch trước sửa và lý do chọn pre-label cho Round 1. |
| 10:20–10:55 | Gán overlap độc lập trước, rồi clip riêng. Nếu trễ quá 5 phút thì giảm clip riêng theo hướng dẫn buổi, giữ overlap và Task 4–5. |
| 10:55–11:15 | Đo IAA v0 và điền Sheet lớp. Nếu script coach chưa có, dùng phương án tính tay trên 10 frame cách đều được nêu trong đề. Chọn 3 điểm đồng thuận thấp. |
| 11:25–11:45 | Phân loại A (lỗi gán), B (quy tắc mơ hồ), C (frame khó). Ghi bằng chứng. Gửi tối thiểu 3 đề xuất có căn cứ từ B/C. Ghi kết quả coach và đưa thay đổi được duyệt vào v1. |
| 11:45–12:10 | Đổi vai, sửa theo v1, đo lại cùng overlap, phân xử team-gold. Kiểm ≥ 60 nhãn từ clip riêng, đối chiếu overlap với team-gold, viết memo. |
| 12:10–13:00 | Hoàn thành 5 slide, xung phong nếu nhóm chọn trình bày, nộp gói và tự làm exit ticket/retro. |

Mỗi annotator gán cùng clip overlap trong task riêng, dùng cùng guideline, cùng dãy frame và cùng bản pre-label gốc nếu áp dụng. Giữ các bản v0 độc lập đến lúc xuất XML. Báo cáo ghi các cặp thực tế được so sánh. Sau khi coach duyệt thay đổi, cập nhật v1, đo lại rồi mới tạo team-gold. QA lấy mẫu ít nhất 60 nhãn từ các clip riêng.

[Hướng dẫn Round 1](docs/round1.md) · [Phần của Tuyền (B)](docs/annotators/B/README.md) · [Phần của Tá (C)](docs/annotators/C/README.md)

## 3. Báo cáo và nộp bài

Lưu tài liệu và kết quả cuối trong [submission](submission/). Xem [hướng dẫn nộp bài](SUBMISSION.md) và [rubric](RUBRIC.md).

Các bản xuất nhãn độc lập của A, B và C nằm trong [submission/cvat_export](submission/cvat_export/). Bản của A là trạng thái hiện tại trên CVAT và còn chờ rà nhãn. Video thô, ảnh pilot và các XML nháp làm việc được lưu riêng.

## Tự kiểm trước khi làm

- F1 theo IoU kiểm tra cặp box/polygon có khớp hình học. Kappa kiểm tra đồng thuận thuộc tính trên các cặp khớp, có tính mức đồng thuận do ngẫu nhiên. Nếu F1 cao nhưng kappa thấp, nhóm sẽ mở lại thuộc tính nào ở frame nào?
- ID switch là cùng đối tượng bị đứt danh tính. Flicker là thuộc tính thay đổi vô cớ qua các frame. Khi đèn đổi thật hoặc vạch bị che rồi hiện lại, bằng chứng nào giúp phân loại đúng từng lỗi?
- Khi hai người đọc cùng một quy tắc ra hai cách, ghi clip/frame, cách hiểu, quy tắc mới cụ thể và số track có thể bị ảnh hưởng. Nếu coach yêu cầu thêm thông tin, nhóm thiếu bằng chứng gì để quyết định?
- Kiểm mẫu đủ trước khi kết luận. Khi 60 nhãn có đúng 3 nhãn mắc lỗi chính, nhóm sẽ xem thêm điều kiện gì trước khi ra quyết định?
