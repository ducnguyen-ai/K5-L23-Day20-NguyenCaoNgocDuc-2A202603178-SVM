# Guideline v1 · Gán nhãn video Road/SVM

Lab Day 20 · Nhóm Nguyễn Cao Ngọc Đức · L2 · 04/12/2026 (Cập nhật từ v0)

Mỗi clip có 50 frame ở 5 fps (1280 × 720). Toàn bộ thành viên bắt buộc nhập chung file schema `cvat-labels.json` **đủ 5 lớp** trước khi gán. Mỗi annotator gán độc lập cùng clip `overlap` trên một task CVAT riêng, giữ nguyên thứ tự frame 0–49 và dùng chế độ **Track** cho cả năm lớp.

## Năm lớp và phạm vi gán (Đã chuẩn hóa theo CR-01 – CR-03)

| Nhãn · hình học | Cách gán và thuộc tính |
| --- | --- |
| `lane` · polyline | Nối tâm vệt sơn từ gần xe ra xa. Giữ một track cho một vạch đứt có thể nhận ra. Điền `position` (L1/R1 là vạch gần nhất bên trái/phải của làn xe đang đi), `style`, `color`, `kind` theo CVAT. |
| `road_curb` · polyline | Bám mép bó vỉa giáp mặt đường. Gán đoạn quan sát được trên video. **[Cập nhật CR-03]:** Ngắt thành track mới khi mép bó vỉa bị gián đoạn vật lý rõ rệt bởi lối rẽ hoặc ngã ba; không nối băng qua khoảng trống lối rẽ. |
| `drivable` · polygon | Khoanh vùng mặt đường xe có thể đi khi đường trống. **[Cập nhật CR-02]:** Bắt buộc tách thành các track riêng biệt giữa `direct` (làn hiện tại xe đang đi) và `alternative` (làn liền kề cùng chiều), không gộp chung thành một polygon lớn. Loại vỉa hè, dải đỗ xe và làn ngược chiều. |
| `road_arrow` · polygon | **[Cập nhật CR-01]:** Bắt buộc gán đầy đủ trên mọi clip có vạch sơn mũi tên. Bao theo biên phần sơn của từng mũi tên gồm thân và đầu mũi tên. Mỗi mũi tên vật lý có một track riêng. |
| `traffic_light` · rectangle | **[Cập nhật CR-01]:** Bắt buộc gán đầy đủ mọi cụm đèn hướng về chiều xe chạy hoặc giao lộ liên quan. Đặt box sát vỏ từng cụm đèn, điền `type`, `facing`, `color` và `edge_zone`. **[Cập nhật CR-04]:** Bắt buộc đặt `color=unknown` tại các frame chói sáng mạnh (`clip-a-03` f30–f49) hoặc góc nhìn/che khuất làm màu không đủ bằng chứng xác định. |

## Quy tắc theo thời gian

1. **Giữ ID.** Một đối tượng vật lý giữ cùng track qua các frame và khi đổi vị trí trên ảnh. Hai đối tượng riêng có hai track.
2. **Xử lý che khuất.** Nếu đối tượng còn thấy một phần, bật `occluded` và chỉnh hình theo phần thấy được. Khi mất hình hoàn toàn, dùng `outside`. Nối lại ID chỉ khi vị trí, hướng và hình học đủ cho thấy đó là cùng đối tượng.
3. **Bắt đầu track.** Chọn frame đầu tiên đủ bằng chứng nhận diện lớp và vẽ được hình. Dùng keyframe khi đối tượng vào khung hoặc đổi hình nhanh.
4. **Kết thúc track.** Đặt `outside` ở frame đầu tiên đối tượng ra khỏi khung hoặc mất hoàn toàn. Khi xuất hiện lại mà chưa đủ bằng chứng nối ID, tạo track mới và ghi lý do.
5. **Đổi thuộc tính.** Đặt keyframe ở frame có bằng chứng thay đổi thật. Với đèn, rà frame trước và sau khi `color` thay đổi (không đoán màu theo frame trước đó khi bị lóa sáng). Rà lại hình học giữa các keyframe trước khi xuất XML.

## Bảng tóm tắt thay đổi từ v0 → v1

| Mã đề xuất | Nội dung cập nhật chính | Phạm vi áp dụng |
| --- | --- | --- |
| `CR-01` | Thống nhất schema bắt buộc đủ 5 lớp (`cvat-labels.json`) cho tất cả annotator. | Toàn bộ clip (`overlap` và 6 clip riêng) |
| `CR-02` | Quy định tách riêng track polygon `drivable` cho `direct` và `alternative`. | `overlap` f00–f49, các đoạn mở rộng làn |
| `CR-03` | Quy định ngắt track `road_curb` khi gián đoạn vật lý tại lối rẽ/ngã ba. | `overlap` f00–f49, `clip-b-03` |
| `CR-04` | Chuẩn hóa quy tắc đặt `color=unknown` cho `traffic_light` khi bị lóa nắng/chói sáng. | `clip-a-03` f30–f49 |