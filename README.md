# media-downloader

Save a video, song or photo from a public link. Runs on your own computer, with no account and no upload to any third-party site.

It is one Python script, `media_dl.py`. It can be used two ways:

- **From the command line** with `python media_dl.py`, by anyone.
- **As a Claude skill**, using the `SKILL.md` file in this folder. Claude runs the same script.

It works with [yt-dlp](https://github.com/yt-dlp/yt-dlp) (video and audio from 1000+ sites) and falls back to [gallery-dl](https://github.com/mikf/gallery-dl) (photos, galleries, carousels).

## What you need

1. **Python 3.8 or newer.** Check with `python3 --version`.
2. **yt-dlp and gallery-dl:** `pip install -U yt-dlp gallery-dl`
3. **ffmpeg**, to merge video and audio and to make mp3.
   - macOS: `brew install ffmpeg`
   - Debian or Ubuntu: `sudo apt install ffmpeg`
   - Windows: `winget install Gyan.FFmpeg`

## Use

```bash
python media_dl.py "https://www.instagram.com/reels/XXXX/"        # saves to ~/Downloads/media
python media_dl.py LINK1 LINK2                                    # several links at once
python media_dl.py LINK --audio                                   # audio only, as mp3
python media_dl.py LINK --out ~/Videos/saved                      # choose the folder
python media_dl.py LINK --cookies-from-browser chrome             # use your own login (opt-in)
```

On Windows, use `py media_dl.py` if `python` is not found. Set `MEDIA_DL_DIR` to change the default folder.

Files are named `site_uploader_id.ext`. The script prints the folder when it finishes, and exits with an error code if any link failed.

## How it picks a tool

- yt-dlp first, then gallery-dl if that fails.
- Instagram `/p/` posts (photos and carousels) try gallery-dl first.
- No cookies are used unless you pass `--cookies-from-browser`.

## Troubleshooting

- **"Missing tools".** Run `pip install -U yt-dlp gallery-dl`.
- **A site stopped working.** Update both tools with the same command. Sites change often.
- **"429 Too Many Requests".** Wait a few minutes. Cloud servers and shared networks hit this most.
- **Private, deleted or login-gated.** Retry with `--cookies-from-browser chrome` (or `firefox`). This reads your own browser login, so use it only for content you may access.
- **No sound or no merge.** Install ffmpeg.

## Use responsibly

For personal use. Respect copyright and the terms of each site.

## Files

- `media_dl.py`: the script
- `SKILL.md`: the Claude skill description and instructions
