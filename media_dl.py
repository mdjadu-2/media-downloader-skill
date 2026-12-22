#!/usr/bin/env python3
"""Download public media (video or photos) from almost any link.

Usage: python media_dl.py URL [URL ...] [--out DIR] [--audio] [--cookies-from-browser NAME]

Default folder: $MEDIA_DL_DIR or ~/Downloads/media
Order: yt-dlp (video, 1000+ sites) then gallery-dl (images, galleries, carousels).
Instagram /p/ posts go gallery-dl first (photos/carousels). No cookies unless opted in.
"""
import argparse, os, shutil, subprocess, sys
from pathlib import Path


def find(tool):
    p = shutil.which(tool)
    if p:
        return [p]
    mod = tool.replace("-", "_")
    r = subprocess.run([sys.executable, "-m", mod, "--version"], capture_output=True)
    return [sys.executable, "-m", mod] if r.returncode == 0 else None


def run(cmd):
    print("+", " ".join(cmd))
    return subprocess.run(cmd).returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="+")
    ap.add_argument("--out", default=os.environ.get("MEDIA_DL_DIR", str(Path.home() / "Downloads" / "media")))
    ap.add_argument("--audio", action="store_true", help="audio only (mp3) via yt-dlp")
    ap.add_argument("--cookies-from-browser", metavar="BROWSER", help="e.g. chrome, firefox (opt-in)")
    a = ap.parse_args()

    out = Path(a.out).expanduser()
    out.mkdir(parents=True, exist_ok=True)
    ytdlp, gdl = find("yt-dlp"), find("gallery-dl")
    if not ytdlp or not gdl:
        sys.exit("Missing tools. Run: pip install -U yt-dlp gallery-dl")

    fails = 0
    for url in a.urls:
        if not url.lower().startswith(("http://", "https://")):
            print(f"SKIP not a link: {url}")
            fails += 1
            continue
        yt = ytdlp + ["-o", str(out / "%(extractor)s_%(uploader)s_%(id)s.%(ext)s"), "--no-playlist", url]
        if a.audio:
            yt[1:1] = ["-x", "--audio-format", "mp3"]
        gd = gdl + ["-D", str(out), url]
        if a.cookies_from_browser:
            yt += ["--cookies-from-browser", a.cookies_from_browser]
            gd += ["--cookies-from-browser", a.cookies_from_browser]
        ig_post = "instagram.com/p/" in url.lower()
        order = [gd, yt] if ig_post and not a.audio else [yt, gd]
        if not any(run(c) == 0 for c in order):
            print(f"FAILED {url}\n  Private, deleted or login-gated? Retry with --cookies-from-browser chrome (your own login).")
            fails += 1
    print(f"\nSaved to: {out}")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
