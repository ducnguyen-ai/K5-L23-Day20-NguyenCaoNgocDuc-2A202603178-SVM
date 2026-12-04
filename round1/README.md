# Task 3 · Round 1 gán độc lập

## Chuẩn bị task CVAT

1. Dùng [guideline v0](../submission/guideline_v0.md) và [bộ nhãn CVAT Raw](../cvat-labels.json) đã thống nhất. Mỗi clip có 50 frame, để **Frame step = 1**.
2. Mỗi annotator tạo task riêng từ cùng `overlap.mp4`. Nếu dùng pre-label, tất cả lấy cùng [bản nháp overlap](overlap-drivable.xml) và nhập theo định dạng **CVAT 1.1** trên task mới. Task đã có nhãn thì lưu bản hiện tại trước để tránh thay nhầm.
3. Các bản nháp theo clip chỉ có `drivable`, theo [kết quả pilot Task 2](../submission/prelabel_report.md). `drivable` vẫn cần chỉnh biên làn và phần mặt đường bị chói. Các lớp `lane`, `road_curb`, `road_arrow` và `traffic_light` được gán trong vòng độc lập.

| Clip | XML nháp |
| --- | --- |
| Overlap | [Bản chung](overlap-drivable.xml) |
| A01 · A02 · A03 | [A01](clip-a-drivable.xml) · [A02](clip-a-02-drivable.xml) · [A03](clip-a-03-drivable.xml) |
| B01 · B02 · B03 | [B01](clip-b-drivable.xml) · [B02](clip-b-02-drivable.xml) · [B03](clip-b-03-drivable.xml) |

## Gán, rà và xuất

1. Gán overlap trước, rồi các clip riêng theo [bàn giao của nhóm](https://github.com/ducnguyen-ai/K5-L23-Day20-NguyenCaoNgocDuc-2A202603178-SVM/issues/1). Hoàn thành bản overlap của mình trước khi xem bản của thành viên khác.
2. Mỗi đối tượng vật lý giữ ID xuyên clip. Rà cảnh vào/ra khung, che khuất và chỗ cần keyframe. Chỉ đổi `color` khi có bằng chứng màu đèn đổi thật. Ghi lại ca ngắt hoặc nối track chưa rõ bằng tên clip, số frame và lý do.
3. Xuất **CVAT for video 1.1**, lấy XML và đặt tên `team_clip_annotator.xml`, dùng mã nhóm, ID clip thật và hậu tố annotator đã thống nhất. Ghi những track đã sửa theo [mẫu nhật ký](track_edits.csv).
4. Lưu nguyên các XML overlap v0 của từng annotator để đo đồng thuận. Reviewer kiểm chéo clip riêng và ghi mã lỗi vào phiếu QC khi các bản độc lập đã được xuất.
