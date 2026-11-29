---
name: "yt-dlp-media"
description: "Use when the user wants to download or extract video/audio, subtitles, thumbnails or metadata from a URL with yt-dlp, or convert/trim/merge media with ffmpeg."
---

# yt-dlp + ffmpeg

Source: github.com/yt-dlp/yt-dlp (Unlicense, public domain; releases are date-tagged, e.g. 2026.11.23). Supports 1000+ sites.

## Legal line
The tool is legal; the content may not be. Download only the user's own content, Creative Commons/public-domain media, or material the site's terms allow. Don't help bypass DRM, paywalls, or download copyrighted films/music for redistribution. Never put downloaded public-figure photos into deliverables.

## Where it runs
This cloud workspace's shell usually can't reach video sites (allowlist). Run on the user's machine (device bash / Desktop Commander) or give the user the command. Don't retry via other tools if blocked.

## Install / update
```bash
pip install -U "yt-dlp[default]"    # or: brew install yt-dlp / winget install yt-dlp.yt-dlp
yt-dlp -U                            # self-update (binary installs)
# ffmpeg is required for merging/convert: brew install ffmpeg / winget install Gyan.FFmpeg / apt install ffmpeg
```

## Common commands
```bash
yt-dlp -F URL                                   # list formats
yt-dlp -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 URL
yt-dlp -x --audio-format mp3 --audio-quality 0 URL          # audio only
yt-dlp --write-subs --write-auto-subs --sub-langs "ar,en" --convert-subs srt --skip-download URL
yt-dlp --embed-subs --embed-thumbnail --embed-metadata URL
yt-dlp -o "%(upload_date)s - %(title)s [%(id)s].%(ext)s" -P ~/Downloads URL
yt-dlp --download-sections "*00:01:30-00:02:45" URL         # clip only
yt-dlp --yes-playlist -o "%(playlist_index)03d - %(title)s.%(ext)s" PLAYLIST_URL
yt-dlp -a urls.txt --download-archive done.txt               # batch, skip already done
yt-dlp -j --skip-download URL | jq '{title,duration,uploader}'   # metadata JSON
yt-dlp --cookies-from-browser chrome URL        # user's own logged-in content only
```
Useful: `-N 4` concurrent fragments, `--restrict-filenames` (ASCII names), `--limit-rate 5M`, `--no-overwrites`, `-S "res:1080,codec:h264"` sort preference.

## Python
```python
import yt_dlp
opts = {'format': 'bv*[height<=720]+ba/b', 'outtmpl': '%(title)s.%(ext)s', 'merge_output_format': 'mp4'}
with yt_dlp.YoutubeDL(opts) as ydl:
    info = ydl.extract_info(url, download=True)
```

## ffmpeg after download
```bash
ffmpeg -i in.mp4 -ss 00:00:10 -to 00:00:40 -c copy clip.mp4          # trim, no re-encode
ffmpeg -i in.mp4 -vf "scale=1080:-2" -c:v libx264 -preset veryfast -crf 23 -c:a aac out.mp4
ffmpeg -i in.mp4 -vn -c:a libmp3lame -q:a 2 audio.mp3
ffmpeg -i in.mp4 -vf subtitles=subs.srt out_burned.mp4                # burn Arabic subs (needs font with Arabic)
ffmpeg -i in.mp4 -vf "crop=ih*9/16:ih" vertical.mp4                    # 9:16 for Reels/TikTok
```

## Troubleshooting
- "Requested format not available" → `-F` then pick; or `-f b`.
- Extractor errors / 403 → `yt-dlp -U` first (sites change often).
- Merging fails → ffmpeg missing.
- Report honestly when a download fails; never claim success without the file.