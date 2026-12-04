# Đồng thuận trên overlap clip

- **Clip & phạm vi:** `overlap.mp4` (50 frame, index 0–49, tốc độ 5 fps, độ phân giải 1280 × 720).
- **Cặp annotator đối chiếu và XML tương ứng:**
  - **Vòng v0 (gán độc lập):**
    - Cặp A–B: `submission/cvat_export/team_overlap_A.xml` (Nguyễn Cao Ngọc Đức, 13 tracks) vs `submission/cvat_export/team_overlap_B.xml` (Đặng Anh Tuyền, 14 tracks).
    - Cặp B–C: `submission/cvat_export/team_overlap_B.xml` (Đặng Anh Tuyền, 14 tracks) vs `submission/cvat_export/team_overlap_C.xml` (Lê Trung Tá, 19 tracks).
    - Cặp A–C: `submission/cvat_export/team_overlap_A.xml` (Nguyễn Cao Ngọc Đức, 13 tracks) vs `submission/cvat_export/team_overlap_C.xml` (Lê Trung Tá, 19 tracks).
  - **Vòng v1 & Team-gold:** Đang chờ đồng bộ lại phần nhãn rà bổ sung của A và cập nhật theo kết quả duyệt Form (`CR-01` đến `CR-04`) để xuất bản chuẩn `submission/cvat_export/team_overlap_gold.xml`.
- **Phương pháp, công cụ & ngưỡng:** Đối chiếu từng frame (0–49) xuất từ CVAT định dạng **CVAT for video 1.1** bằng script kiểm tra tự động của nhóm (`calc_metrics.py`). Áp dụng ngưỡng khớp hình học **IoU ≥ 0,50** cho các lớp polygon/box (`drivable`, `road_arrow`, `traffic_light`), khoảng cách điểm trung bình theo pixel (px) cho polyline (`lane`, `road_curb`), và chỉ số Cohen’s kappa cho thuộc tính trên các cặp khớp hình học.

| Chỉ số | Lớp/thuộc tính | v0 | v1 | Bằng chứng và nhận xét |
| --- | --- | --- | --- | --- |
| Precision / Recall / F1 | Box & Polygon (`drivable`, `road_arrow`, `traffic_light`) | A–B: `0,753 / 0,604 / 0,670`<br>B–C: `0,274 / 0,227 / 0,248`<br>A–C: `0,082 / 0,055 / 0,066` | Chờ đồng bộ v1 | A–B đạt `F1 = 0,670` (64 TP) nhờ cùng tách `drivable` theo từng làn; C gộp 1 vùng `drivable` lớn và gán thêm 6 track `road_arrow` khiến IoU từng phần bị phân mảnh. |
| Độ lệch polyline (px) | `lane`, `road_curb` | A–B: `21,15 px`<br>B–C: `35,58 px`<br>A–C: `26,82 px` | Chờ đồng bộ v1 | Số lượng track `lane` khá đồng đều (A: 7, B: 6, C: 6), nhưng `road_curb` lệch số đoạn (A: 1, B: 1, C: 3 tracks) làm tăng độ lệch trung bình của cặp B–C lên `35,58 px`. |
| Cohen’s kappa | Thuộc tính trên các cặp khớp (`type`, `position`, `color`, `facing`) | A–B: `0,111`<br>B–C: `0,720`<br>A–C: `-0,538` | Chờ đồng bộ v1 | B–C đạt mức đồng thuận thuộc tính tốt (`kappa = 0,720`) trên các đối tượng khớp; A–B thấp (`0,111`) do khác cách gán thuộc tính `type` của `drivable` (`direct` vs `alternative`). |
| ID switch | Toàn bộ 5 lớp | A: `0` · B: `0` · C: `0` | Chờ đồng bộ v1 | Không phát sinh nhảy ID giữa chừng trong cùng một file export nhờ duy trì xuyên suốt từ bản nháp Round 1 và gán thủ công theo track. |
| Flicker | Thuộc tính theo thời gian | A: `0` · B: `0` · C: `0` | Chờ đồng bộ v1 | Kiểm tra chuỗi thuộc tính trên cả 13 tracks (A), 14 tracks (B) và 19 tracks (C) đều không có hiện tượng nhấp nháy thuộc tính qua các frame liên tiếp. |

## Ba điểm đồng thuận thấp

| Clip/frame | Chỉ số hoặc quan sát | ID ca |
| --- | --- | --- |
| `overlap` f00–f49 (`road_arrow`) | C gán đầy đủ 6 track `road_arrow`, trong khi B dùng schema 4 lớp và A chưa gán lớp này (0 track), kéo Recall/F1 của cặp B–C xuống `0,248` và A–C xuống `0,066`. | `EC-04` |
| `overlap` f00–f49 (`drivable`) | C gộp mặt đường thành 1 polygon duy nhất, còn A tách 5 track và B tách 4 track (`direct` và `alternative`), làm cặp B–C chỉ khớp 29 TP trên tổng số 205 instance. | `EC-05` |
| `overlap` f00–f49 (`traffic_light` & `road_curb`) | A còn thiếu toàn bộ lớp `traffic_light` (đang chờ rà nhãn), đồng thời C tách `road_curb` thành 3 đoạn ngắn thay vì 1 polyline liên tục như A và B (độ lệch `35,58 px`). | `EC-06` |

## Đối chiếu team-gold

| Bản đối chiếu | Lớp/thuộc tính | F1 | Kappa |
| --- | --- | --- | --- |
| `team_overlap_A.xml` (v0) vs `team_overlap_gold.xml` | Tổng hợp 5 lớp | Chờ chốt team-gold | Chờ chốt team-gold |
| `team_overlap_B.xml` (v0) vs `team_overlap_gold.xml` | Tổng hợp 5 lớp | Chờ chốt team-gold | Chờ chốt team-gold |
| `team_overlap_C.xml` (v0) vs `team_overlap_gold.xml` | Tổng hợp 5 lớp | Chờ chốt team-gold | Chờ chốt team-gold |