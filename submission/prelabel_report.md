# Task 2 · Đánh giá pre-label

- **Clip pilot:** `clip-a-03.mp4` (A03, 50 frame, 5 fps). Tệp [XML pre-label gốc](task2/task2-raw.xml) được nhập vào [task pilot riêng trên CVAT](http://localhost:8081/tasks/43/jobs/42). Task pilot dùng để xem lại kết quả thô.
- **YOLOPv2:** `drivable` và `lane`. Vùng lái được chuyển sang polygon. Mặt nạ vạch được chuyển sang polyline và nối theo thời gian.
- **YOLO26m + ByteTrack:** phát hiện và theo vết `traffic_light`, giữ ngưỡng thấp ở lượt pilot để rà lỗi bỏ sót. **YOLOE-26s-seg:** thử theo prompt cho `road_curb`, `road_arrow` và `traffic_light`. YOLOE sinh đề xuất cho bó vỉa và đèn. Lượt này không sinh track mũi tên đủ điều kiện. Thuộc tính màu đèn của nháp là `unknown`.
- **Mẫu đánh giá:** 10 track đầu (`T00`–`T09`) trong tổng số 20 track. ID `Txx` là ID trong XML gốc, bắt đầu từ 0. Các track được sắp theo frame xuất hiện đầu tiên, rồi theo lớp và vị trí khi trùng frame. Mỗi track trong mẫu có một quyết định. `Missed` đếm đối tượng riêng bị bỏ sót trong cả clip, ngoài mẫu 10 track.

## Bảng accept / edit / delete / missed

| Accept | Edit | Delete | Missed xác nhận |
| ---: | ---: | ---: | ---: |
| 0/10 (0%) | 7/10 (70%) | 3/10 (30%) | 3 đối tượng |

| Track | Lớp | Frame đối chiếu | Quyết định | Lý do |
| --- | --- | --- | --- | --- |
| T00 | `drivable` | f00, f25, f49 | Edit | f00 khoanh rộng hơn làn hiện tại. f49 đường bao lấn vùng sát lề và dãy xe đỗ. |
| T01 | `lane` | f00, f18, f34 | Edit | f00 bám mép phải, f18 nằm trên vạch về phía trái. Tách phần bám sai và giữ ID theo vạch vật lý. |
| T02 | `lane` | f04, f20, f36 | Delete | Đường nháp bám mép bó vỉa bên phải thay vì tâm vạch sơn. |
| T03 | `road_curb` | f09–f15 | Edit | Có nhận ra mép bên phải. Đoạn cuối của đường nháp gấp ra khỏi mép bó vỉa, rõ ở f12. |
| T04 | `road_curb` | f18, f24, f28 | Delete | Đường nháp đổi từ lề phải sang giữa mặt đường, rõ ở f24 và f28. |
| T05 | `traffic_light` | f26–f27, f32 | Edit | Bắt đúng cụm bên trái trên cần đèn giữa khung, nhưng chỉ giữ hai frame. Cùng cụm xuất hiện lại dưới ID T10. |
| T06 | `traffic_light` | f26–f27, f33 | Edit | Bắt cụm bên phải cùng cần đèn. Track mất sau f27 rồi xuất hiện lại dưới ID T11. |
| T07 | `road_curb` | f31–f34 | Delete | Đường nháp cắt qua vùng trước nắp capo và mặt đường ở f31/f33. |
| T08 | `traffic_light` | f31–f32 | Edit | Box nhảy giữa hai cụm khác nhau trên cần đèn phía trái. |
| T09 | `traffic_light` | f32–f33 | Edit | Cùng một ID nhảy từ cụm ngoài trái sang cụm giữa. Cụm giữa đổi sang T12 ở f34. |

Ảnh đối chiếu [T00–T02](task2/review-00.jpg), [T03–T06](task2/review-03.jpg) và [T07–T09](task2/review-07.jpg). Các quyết định trong bảng là kết quả rà bản thô của pilot. Giữ bản thô để so với bản đã sửa trong vòng gán.

## ID switch trước khi sửa

**7 lần đổi ID xác nhận được** khi cùng một cụm đèn đổi sang ID khác ở hai frame liên tiếp. Các đoạn mất hộp giữa chừng, như T05 → T10 và T06 → T11, được ghi riêng ở bảng review.

| Frame | Đổi ID | Dấu hiệu nhận diện |
| --- | --- | --- |
| f31 → f32 | T08 → T09 | Cụm ngoài trái trên cần đèn phía trái khung. |
| f33 → f34 | T09 → T12 | Cụm giữa trên cùng cần đèn phía trái. |
| f43 → f44 | T16 → T17 | Cụm đèn hướng về camera ở gần mép phải. |
| f44 → f45 | T17 → T18 | Cùng cụm hướng về camera. |
| f45 → f46 | T18 → T19 | Cùng cụm hướng về camera khi tiến sát mép trên phải. |
| f44 → f45 | T16 → T17 | Cụm đèn phía sau/bên cạnh trên cùng trụ bên phải. |
| f45 → f46 | T17 → T18 | Cùng cụm phía sau/bên cạnh. |

Bằng chứng [cần đèn phía trái](task2/ids-left.jpg) và [trụ đèn bên phải](task2/ids-right.jpg). Những đoạn bị che chưa xác định chắc danh tính chưa tính vào số trên.

## Ba ca model bỏ sót

| ID | Clip/frame | Đối tượng cần gán thêm | Bằng chứng |
| --- | --- | --- | --- |
| T2-M01 | A03 f23–f25 | Mũi tên đi thẳng ở gần camera, trong làn đang đi. | [Khung hình mũi tên](task2/miss-arrow.jpg). XML gốc không có `road_arrow`. |
| T2-M02 | A03 f29–f31 | Mũi tên kế tiếp trên mặt đường, xuất hiện sau khi mũi tên trước đi khỏi phần mặt đường thấy được. | [Khung hình mũi tên](task2/miss-arrow.jpg), hàng dưới. |
| T2-M03 | A03 f37–f40 | Cụm đèn phía phải trên cần đèn cong bên trái khung hình. | [Khung hình đèn và box model](task2/miss-lights.jpg). Cụm này nằm ngoài các box đang hiện. |

## Quyết định cho Round 1

Chỉ dùng nháp `drivable` làm điểm xuất phát, rồi rà biên làn và mặt đường ở đoạn chói. Nếu dùng trên overlap, mọi annotator bắt đầu từ đúng cùng một bản nháp gốc.

Gán độc lập các lớp còn lại. Lượt pilot có 70% track cần sửa, 30% cần bỏ và 7 lần đổi ID đèn đã xác nhận, nên các track vạch, bó vỉa và đèn thô không đưa vào bản nháp chung của Round 1.
