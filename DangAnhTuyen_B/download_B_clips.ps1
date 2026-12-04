$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
New-Item -ItemType Directory -Force work/clips, submission/cvat_export | Out-Null
$base = 'https://github.com/ducnguyen-ai/K5-L23-Day20-NguyenCaoNgocDuc-2A202603178-SVM/releases/download/day20-clips'
foreach ($clip in @('overlap','clip-b','clip-b-03')) {
    $dest = "work/clips/$clip.mp4"
    curl.exe -fL --retry 2 "$base/$clip.mp4" -o $dest
    if ($LASTEXITCODE -ne 0 -or !(Test-Path $dest)) { throw "Download failed: $clip" }
    if (Get-Command ffprobe -ErrorAction SilentlyContinue) {
        ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=width,height,r_frame_rate,nb_read_frames -of default=noprint_wrappers=1 $dest
        if ($LASTEXITCODE -ne 0) { throw "Invalid video: $clip" }
    }
}
