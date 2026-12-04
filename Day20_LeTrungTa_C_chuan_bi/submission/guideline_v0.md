# Guideline v0 · Gán nhãn video Road/SVM

Lab Day 20 · Nhóm Nguyễn Cao Ngọc Đức · L2 · 04/12/2026

Mỗi clip có 50 frame ở 5 fps. Mỗi annotator gán độc lập cùng clip `overlap` trên một task CVAT riêng, giữ nguyên thứ tự frame 0–49. Dùng chế độ **Track** cho cả năm lớp.

## Năm lớp và phạm vi gán

| Nhãn · hình học | Cách gán và thuộc tính |
| --- | --- |
| `lane` · polyline | Nối tâm vệt sơn từ gần xe ra xa. Giữ một track cho một vạch đứt có thể nhận ra. Điền `position` (L1/R1 là vạch gần nhất bên trái/phải của làn xe đang đi), `style`, `color`, `kind` theo CVAT. |
| `road_curb` · polyline | Bám mép bó vỉa giáp mặt đường. Gán đoạn quan sát được trên video. Lớp này giúp xác định ranh đường ở những đoạn thiếu vạch sơn. |
| `drivable` · polygon | Khoanh vùng mặt đường xe có thể đi khi đường trống. `direct` là làn hiện tại. `alternative` là làn liền kề cùng chiều. Loại vỉa hè, dải đỗ xe và làn ngược chiều. |
| `road_arrow` · polygon | Bao theo biên phần sơn của từng mũi tên gồm thân và đầu mũi tên. Mỗi mũi tên vật lý có một track. |
| `traffic_light` · rectangle | Đặt box sát vỏ từng cụm đèn. Điền `type`, `facing`, `color` và `edge_zone` theo schema. Dùng `color=unknown` khi góc nhìn, chói sáng hoặc che khuất làm màu khó xác định. |

Clip overlap có vạch làn, vùng đường chạy và bó vỉa để so hình học. Đoạn vào giao lộ có mũi tên sơn và đèn để kiểm track ngắn, hướng cụm đèn và màu theo thời gian.

## Quy tắc theo thời gian

1. **Giữ ID.** Một đối tượng vật lý giữ cùng track qua các frame và khi đổi vị trí trên ảnh. Hai đối tượng riêng có hai track.
2. **Xử lý che khuất.** Nếu đối tượng còn thấy một phần, bật `occluded` và chỉnh hình theo phần thấy được. Khi mất hình hoàn toàn, dùng `outside`. Nối lại ID chỉ khi vị trí, hướng và hình học đủ cho thấy đó là cùng đối tượng. Ghi lại frame nếu còn phân vân.
3. **Bắt đầu track.** Chọn frame đầu tiên đủ bằng chứng nhận diện lớp và vẽ được hình. Dùng keyframe khi đối tượng vào khung hoặc đổi hình nhanh.
4. **Kết thúc track.** Đặt `outside` ở frame đầu tiên đối tượng ra khỏi khung hoặc mất hoàn toàn. Khi xuất hiện lại mà chưa đủ bằng chứng nối ID, tạo track mới và ghi lý do.
5. **Đổi thuộc tính.** Đặt keyframe ở frame có bằng chứng thay đổi thật. Với đèn, rà frame trước và sau khi `color` thay đổi. Rà lại hình học giữa các keyframe trước khi xuất XML.

## Các ca cần thống nhất khi gán thử

- `overlap` f20–f30: xác định vùng `direct` lúc xe tiếp cận giao lộ và vạch tách làn.
- `overlap` quanh f30: kiểm `facing` và khả năng đọc màu của từng cụm đèn.
- `clip-a-03` f30–f49: ghi frame chói sáng ảnh hưởng đến biên vùng lái hoặc màu đèn.

Ghi ca bất đồng bằng mã clip, số frame và cách xử lý của từng người. Mọi thay đổi lên v1 đi qua Form và quyết định của coach. Đối chiếu schema với Road v2.0 của lớp trước khi khóa v0.
