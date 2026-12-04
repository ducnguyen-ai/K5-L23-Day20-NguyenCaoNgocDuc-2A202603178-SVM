# Nộp bài Day 20 · K5 L2–L3

Checklist của nhóm, đối chiếu theo mục 7 của đề Lab Day 20.

## Gói bài nộp

| Hạng mục | Vị trí và yêu cầu |
| --- | --- |
| Guideline | Đề yêu cầu `submission/guideline_v0.pdf` và `submission/guideline_v1.pdf`, kèm [changelog](submission/changelog.md) ghi ID Form cho từng thay đổi. Nhóm soạn v0 trong [Markdown](submission/guideline_v0.md). |
| Nhãn video | `submission/cvat_export/` chứa XML **CVAT for video 1.1** của từng clip, các bản overlap độc lập và bản team-gold. Tên XML theo dạng `team_clip_annotator.xml`. |
| Pre-label | [prelabel_report.md](submission/prelabel_report.md) ghi model, số accept/edit/delete/missed và ba điểm model bỏ sót. |
| Đồng thuận | [iaa_report.md](submission/iaa_report.md) ghi chỉ số của v0 và v1, cặp bản gán và phạm vi so sánh. |
| Ca khó | [edge_cases.csv](submission/edge_cases.csv) ghi ít nhất 5 ca có bằng chứng và ID của ít nhất 3 đề xuất đã gửi. |
| QA và quyết định | [qc2_sheet.csv](submission/qc2_sheet.csv) ghi mẫu QC2 từ clip riêng. [decision.md](submission/decision.md) ghi số liệu, quyết định và rủi ro còn lại. |
| Trình bày | `submission/present.pdf` gồm 5 slide về clip và pre-label, phân vai, đồng thuận v0 → v1, hai ca khó, quyết định QA và bài học. |

## Trước khi nộp

1. Đối chiếu đủ clip riêng, bản overlap và team-gold theo [README](README.md). Kiểm tra XML có nội dung và đúng clip. Lưu video thô ngoài Git.
2. Đối chiếu số liệu với các bản XML, Sheet lớp và kết quả duyệt Form. Làm exit ticket và retro theo đề.
3. Kiểm ít nhất 60 nhãn trước khi chốt QA. Ra quyết định **Rework** nếu có ít nhất một lỗi nặng hoặc lỗi chính vượt 5%. Nếu còn ca mơ hồ chờ duyệt, chọn **Hold**. Các trường hợp đạt còn lại chọn **Release**.
4. Đối chiếu [rubric](RUBRIC.md), push sản phẩm lên GitHub, mở lại repo kiểm tra link, rồi nộp theo kênh lớp.
