# Nguồn video

[Dashcam Recording (urban)](https://commons.wikimedia.org/wiki/File:Dashcam_Recording_(urban).ogv), Fernost, Wikimedia Commons, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Bản nhóm dùng được cắt, giảm về 5 fps, đổi kích thước thành 1280 × 720 và bỏ âm thanh.

| Clip | Đoạn theo thời gian tệp gốc | Dùng cho |
| --- | --- | --- |
| `overlap.mp4` | 01:02–01:12 | Cả hai annotator gán độc lập, đo v0 và v1. |
| `clip-a.mp4` | 00:52–01:02 | Clip riêng của Đức nếu áp dụng phạm vi rút gọn. |
| `clip-b.mp4` | 01:12–01:22 | Clip riêng của annotator B nếu áp dụng phạm vi rút gọn. |

Trong đoạn overlap có vạch làn, vùng đường xe chạy, bó vỉa, mũi tên sơn và đèn giao thông. Năm lớp đề xuất là `lane`, `drivable`, `road_curb`, `road_arrow`, `traffic_light`. Đèn xuất hiện rõ nhất khi xe tới giao lộ. Chốt lớp và thuộc tính sau khi hai người đã làm pilot theo Road v2.0.

Tệp MP4 giữ ở thư mục `work/clips/` và có thể chia sẻ cùng một bản cho cả hai annotator qua kênh nhóm. Để tạo lại từ nguồn trên một máy có FFmpeg, chạy PowerShell tại thư mục repo:

```powershell
New-Item -ItemType Directory -Force work/clips | Out-Null
curl.exe -fL 'https://upload.wikimedia.org/wikipedia/commons/e/ea/Dashcam_Recording_%28urban%29.ogv' -o work/clips/urban-source.ogv
ffmpeg -ss 62 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/overlap.mp4
ffmpeg -ss 52 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/clip-a.mp4
ffmpeg -ss 72 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/clip-b.mp4
```
