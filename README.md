# Lab Day 20 · Xưởng nhãn video Road/SVM

Nhóm trưởng Nguyễn Cao Ngọc Đức (`2A202603178`, L2). Nhóm đăng ký 4 người, hiện có 3 người gán nhãn.

## Phân công

| Người | Round 1 | Round 2 |
| --- | --- | --- |
| Đức (A) | Gán độc lập `overlap.mp4`, `clip-a.mp4` và `clip-a-03.mp4`. Giữ guideline v0 và đề xuất gửi coach. | Sửa bản A theo v1 rồi xuất XML. Khi các bản v1 đã khóa, chủ trì phân xử team-gold và tổng hợp gói nộp. |
| `trantholam2k4` (B) | Gán độc lập `overlap.mp4`, `clip-b.mp4` và `clip-b-03.mp4`. Giữ XML pre-label gốc và phụ trách tổng hợp IAA sau khi nhận đủ ba bản overlap v0. | Sửa bản B theo v1, tính lại IAA trên cùng phạm vi và phụ trách QA chéo. |
| `trungta` (C) | Gán độc lập `overlap.mp4`, nhận `clip-a-02.mp4` từ Đức và `clip-b-02.mp4` từ B. | Sửa bản C theo v1, xuất XML v1 và tham gia đối chiếu các ca khó. |

Ba người làm **cùng một clip overlap** trên ba task CVAT riêng. Dùng cùng video, frame, guideline và cùng pre-label nếu áp dụng. Giữ độc lập đến khi cả ba xuất XML v0. Đo theo từng cặp A–B, A–C và B–C trên cùng phạm vi frame. Sau triage và quyết định của coach, mỗi người sửa trên bản riêng rồi xuất v1 để đo lại trước khi tạo team-gold.

Overlap dùng để đo đồng thuận. Sáu clip riêng chia đều cho ba người, mỗi người hai clip và kiểm chéo phần của nhau. Đề gốc yêu cầu sáu clip riêng và kiểm ít nhất 60 nhãn từ các clip riêng.

### Bàn giao cho Trungta

1. Tải [overlap chung](https://github.com/ducnguyen-ai/K5-L23-Day20-NguyenCaoNgocDuc-2A202603178-SVM/releases/download/day20-clips/overlap.mp4), [A02 từ Đức](https://github.com/ducnguyen-ai/K5-L23-Day20-NguyenCaoNgocDuc-2A202603178-SVM/releases/download/day20-clips/clip-a-02.mp4) và [B02 từ B](https://github.com/ducnguyen-ai/K5-L23-Day20-NguyenCaoNgocDuc-2A202603178-SVM/releases/download/day20-clips/clip-b-02.mp4).
2. Đọc [guideline v0](submission/guideline_v0.md) và dùng [schema CVAT Raw](cvat-labels.json) để tạo ba task video, mỗi task một MP4, **Frame step = 1**. Chốt cùng nhóm bản pre-label gốc nếu dùng cho overlap.
3. Gán overlap độc lập trước, rồi gán A02 và B02. Xuất **CVAT for video 1.1**, lấy XML và gửi lại cho Đức. Dùng hậu tố annotator `_C` để tránh lẫn với file của A và B.

## Luồng làm việc

| Mốc trong đề | Kết quả cần có |
| --- | --- |
| 09:30–10:00 | Nhận clip, quyền CVAT, Road v2.0 và Sheet/Form lớp. Chốt 4–5 lớp theo clip thật, viết v0 một trang, gán thử 3 frame và ghi ít nhất 3 ca pilot. |
| 10:00–10:20 | Chạy một model hoặc dùng phương án dự phòng của coach trên một clip. Nhập CVAT, review 10 track đầu, ghi 3 điểm bỏ sót, ID switch trước sửa và lý do chọn pre-label cho Round 1. |
| 10:20–10:55 | Gán overlap độc lập trước, rồi clip riêng. Nếu trễ quá 5 phút thì giảm clip riêng theo hướng dẫn buổi, giữ overlap và Task 4–5. |
| 10:55–11:15 | Đo IAA v0 và điền Sheet lớp. Nếu script coach chưa có, dùng phương án tính tay trên 10 frame cách đều được nêu trong đề. Chọn 3 điểm đồng thuận thấp. |
| 11:25–11:45 | Phân loại A (lỗi gán), B (quy tắc mơ hồ), C (frame khó). Ghi bằng chứng. Gửi tối thiểu 3 đề xuất có căn cứ từ B/C. Ghi kết quả coach và đưa thay đổi được duyệt vào v1. |
| 11:45–12:10 | Đổi vai, sửa theo v1, đo lại cùng overlap, phân xử team-gold. Kiểm ≥ 60 nhãn từ clip riêng, đối chiếu overlap với team-gold, viết memo. |
| 12:10–13:00 | Hoàn thành 5 slide, xung phong nếu nhóm chọn trình bày, nộp gói và tự làm exit ticket/retro. |

## Kết nối và kiểm tra đầu vào

- Clip của nhóm lấy từ dashcam ban ngày CC0. `clip-a.mp4` đã có trên CVAT local của Đức. [GitHub Releases](https://github.com/ducnguyen-ai/K5-L23-Day20-NguyenCaoNgocDuc-2A202603178-SVM/releases/tag/day20-clips) · [Mốc cắt và nguồn clip](slides/CREDITS.md).
- Điền mã nhóm, URL CVAT lớp, Sheet/Form lớp và vị trí clip coach phát tại đây khi được cấp.
- Trên CVAT lớp, kiểm tra video mở ở frame step 1, 50 frame/clip với pack 10 giây × 5 fps, hoặc theo cấu hình coach xác nhận. Xác nhận chế độ Track và một lượt nhập/xuất **CVAT for video 1.1**. Dùng ba bản overlap riêng cho A/B/C và một bản để phân xử.
- Khi tạo project hoặc task mới trên CVAT, mở **Labels → Raw**, dán toàn bộ nội dung [cvat-labels.json](cvat-labels.json) rồi bấm **Done**. Nếu tạo task trong một project đã có bộ nhãn này, chọn project để dùng chung schema.
- Chọn pre-label theo lớp thực sự xuất hiện và ghi rõ giới hạn. Ghi cả trường hợp model không phủ một lớp của guideline. Chuẩn bị phương án dùng pre-label dự phòng của coach.
- Repo học viên được đề nhắc là `Lab-K5/K5-L23-Day20-SVM-Student`. Khi nhận đường dẫn hoặc ZIP có quyền, kiểm tra README, GUIDE, RULES, RUBRIC, SUBMISSION, guideline và chạy self-test theo hướng dẫn của repo. CVAT lớp, guideline Road v2.0 và Form vẫn cần thông tin từ coach.

## Gói nộp

Dùng `submission/` để gom bản cuối. Thư mục `work/` giữ bản trung gian. Đặt XML xuất cuối dạng `team_clip_annotator.xml`, theo ID thật và quy ước chính thức khi nhận được. Giữ nguyên lịch sử v0/v1 ở `work/` để đối chiếu.

[Guideline v0 của nhóm](submission/guideline_v0.md).

| Hạng mục | Tệp hoặc bằng chứng |
| --- | --- |
| Guideline | `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md` với ID form cho từng thay đổi |
| Nhãn | `cvat_export/` với export từng clip, mỗi annotator một bản overlap và một bản team-gold |
| Đo lường | `iaa_report.md`, `prelabel_report.md` |
| Ca khó | `edge_cases.csv` với ≥ 5 ca có bằng chứng, ≥ 3 ID form. Tiêu chí chấm yêu cầu ≥ 1 đề xuất được coach duyệt. |
| QA | `qc2_sheet.csv`, `decision.md` |
| Trình bày | `present.pdf` với 5 slide, gồm clip và pre-label, phân vai, IAA v0 → v1, hai ca khó và kết quả duyệt, quyết định QA và bài học |

Với QC2, dùng danh mục mã chính thức của lớp và bốn mã video trong đề. `QCV-21` là ID sai, `QCV-22` là thuộc tính flicker, `QCV-23` là hình học giật và `QCV-24` là vòng đời track sai. `QCV-23` là lỗi nhẹ, ba mã còn lại là lỗi chính. Khi chốt memo, mẫu dưới 60 nhãn thì kiểm thêm. Có ít nhất một lỗi nặng hoặc lỗi chính vượt 5% thì Rework. Nếu còn ca mơ hồ chờ quyết định thì Hold. Các trường hợp còn lại Release.

Điểm chính tối đa 100. Present thưởng tối đa +10. Xung phong +4 hoặc bốc thăm +1, chất lượng trình bày +4, hỏi hoặc trả lời hay +2. Bằng chứng là phần trình bày thực tế và ghi nhận của coach. Hai clip stretch dành cho nhóm xong sớm, 0 điểm. Các mục này chưa thực hiện.

## Tự kiểm trước khi làm

- F1 theo IoU kiểm tra cặp box/polygon có khớp hình học. Kappa kiểm tra đồng thuận thuộc tính trên các cặp khớp, có tính mức đồng thuận do ngẫu nhiên. Nếu F1 cao nhưng kappa thấp, nhóm sẽ mở lại thuộc tính nào ở frame nào?
- ID switch là cùng đối tượng bị đứt danh tính. Flicker là thuộc tính thay đổi vô cớ qua các frame. Khi đèn đổi thật hoặc vạch bị che rồi hiện lại, bằng chứng nào giúp phân loại đúng từng lỗi?
- Khi hai người đọc cùng một quy tắc ra hai cách, ghi clip/frame, cách hiểu, quy tắc mới cụ thể và số track có thể bị ảnh hưởng. Nếu coach yêu cầu thêm thông tin, nhóm thiếu bằng chứng gì để quyết định?
- Kiểm mẫu đủ trước khi kết luận. Khi 60 nhãn có đúng 3 nhãn mắc lỗi chính, nhóm sẽ xem thêm điều kiện gì trước khi ra quyết định?
