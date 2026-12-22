---
name: media-downloader
description: Download video, audio or photos from a pasted public link (YouTube, Instagram, X, TikTok, Facebook, Reddit and 1000+ sites) to a local folder with yt-dlp and gallery-dl. Use when the user shares a link and says download or save this.
---

# Media downloader

Runs on the user's own computer. Cloud sandboxes usually block media hosts, so never claim a download happened there. Run it only where a local shell is connected; otherwise give the user the command.

## Steps
1. Take the pasted link. Any public site.
2. Run: `python media_dl.py "<link>"` (several links allowed; `--audio` for mp3).
3. Files land in `$MEDIA_DL_DIR` or `~/Downloads/media`. Override with `--out "<folder>"`.
4. Reply with the saved path, in one line.

## How it works
- yt-dlp first (video and audio, 1000+ sites), gallery-dl as fallback (photos, galleries, carousels).
- Instagram `/p/` posts try gallery-dl first.
- No cookies by default, no telemetry, no third-party downloader sites.

## Setup (once)
`pip install -U yt-dlp gallery-dl`. ffmpeg is needed for merging video and for mp3. If a site breaks, update both tools and retry first.

## Failures
- Private, deleted or login-gated: only then offer `--cookies-from-browser chrome` (the user's own login). It is opt-in, so ask first.
- 429 or rate limit: wait a few minutes.
- Personal use only. Respect copyright and each site's terms.
