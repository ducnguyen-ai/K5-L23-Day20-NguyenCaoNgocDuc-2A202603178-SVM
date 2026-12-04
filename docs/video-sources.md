# Nguồn video

[Dashcam Recording (urban)](https://commons.wikimedia.org/wiki/File:Dashcam_Recording_(urban).ogv), Fernost, Wikimedia Commons, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Bản nhóm dùng được cắt, giảm về 5 fps, đổi kích thước thành 1280 × 720 và bỏ âm thanh.

| Clip | Đoạn theo thời gian tệp gốc | Dùng cho |
| --- | --- | --- |
| `overlap.mp4` | 01:02–01:12 | Clip chung để gán độc lập, đo v0 và v1. |
| `clip-a.mp4` | 00:52–01:02 | Clip riêng 01 của Đức. |
| `clip-a-02.mp4` | 00:42–00:52 | Clip riêng của Lê Trung Tá, chuyển từ Đức. |
| `clip-a-03.mp4` | 01:22–01:32 | Clip riêng 03 của Đức. Đoạn có đèn, mũi tên sơn và chói sáng khi vào giao lộ. |
| `clip-b.mp4` | 01:12–01:22 | Clip riêng 01 của annotator B. |
| `clip-b-02.mp4` | 01:32–01:42 | Clip riêng của Lê Trung Tá, chuyển từ Đặng Anh Tuyền. |
| `clip-b-03.mp4` | 01:42–01:52 | Clip riêng 03 của annotator B. Có vạch phân nhánh và đoạn rẽ. |

Trong đoạn overlap có vạch làn, vùng đường xe chạy, bó vỉa, mũi tên sơn và đèn giao thông. Năm lớp đề xuất là `lane`, `drivable`, `road_curb`, `road_arrow`, `traffic_light`. Đèn xuất hiện rõ nhất khi xe tới giao lộ. Chốt lớp và thuộc tính sau khi hai người đã làm pilot theo Road v2.0.

Tệp MP4 giữ ở thư mục `work/clips/` và có thể chia sẻ cùng một bản cho cả hai annotator qua kênh nhóm. Để tạo lại từ nguồn trên một máy có FFmpeg, chạy PowerShell tại thư mục repo:

```powershell
New-Item -ItemType Directory -Force work/clips | Out-Null
curl.exe -fL 'https://upload.wikimedia.org/wikipedia/commons/e/ea/Dashcam_Recording_%28urban%29.ogv' -o work/clips/urban-source.ogv
ffmpeg -ss 62 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/overlap.mp4
ffmpeg -ss 52 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/clip-a.mp4
ffmpeg -ss 72 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/clip-b.mp4
ffmpeg -ss 42 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/clip-a-02.mp4
ffmpeg -ss 82 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/clip-a-03.mp4
ffmpeg -ss 92 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/clip-b-02.mp4
ffmpeg -ss 102 -i work/clips/urban-source.ogv -t 10 -vf 'fps=5,scale=1280:-2' -an -c:v libx264 -crf 20 -movflags +faststart work/clips/clip-b-03.mp4
```
