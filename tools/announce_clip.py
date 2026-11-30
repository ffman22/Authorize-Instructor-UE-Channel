#!/usr/bin/env python3
"""Announcement clip for a video that just went public: one frame from it on top with a slow push-in
(optional logo over it) and the animated "watch on YouTube" splash below. Nothing is published here.

Usage: announce_clip.py SOURCE --at S --keyword WORD --out FILE [--crop X:Y:W:H] [--logo PNG]
                        [--seconds 7]
The reel audio starts 2 s before the chosen frame.
"""
import argparse
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_video as bv  # noqa: E402
import rights_gate  # noqa: E402

BAND_H = 810                           # 4:3 shot at the top of the frame
SPLASH_TOP, SPLASH_FROM, SCALE = 845, 440, 0.8   # splash block moved under the shot, clear of the Reels UI
LOGO_W, LOGO_AT = 250, (40, 70)
ZOOM = 1.12                            # push-in on the still over the whole clip


def still(source, at, folder):
    """The exact source frame at `at` seconds."""
    out = folder / "still.png"
    bv.run_ffmpeg(["-ss", f"{at:.3f}", "-i", str(source), "-frames:v", "1", str(out)], "still frame")
    return Image.open(out).convert("RGBA")


def push_in(shot, box, t, size):
    """`box` of the shot resized to `size`, zoomed t (0..1) of the way to ZOOM around its centre."""
    x, y, w, h = box
    z = 1 + (ZOOM - 1) * t
    left, top = x + w * (1 - 1 / z) / 2, y + h * (1 - 1 / z) / 2
    return shot.resize(size, Image.LANCZOS, box=(left, top, left + w / z, top + h / z))


def frames(folder, seconds, keyword, font, shot, box, logo):
    band = ImageEnhance.Brightness(ImageEnhance.Contrast(shot).enhance(1.12)).enhance(1.12)
    side = shot.height * bv.W // bv.H
    back = shot.resize((bv.W, bv.H), box=((shot.width - side) / 2, 0, (shot.width + side) / 2, shot.height))
    back = back.filter(ImageFilter.GaussianBlur(40))
    last = int(seconds * bv.FPS)
    for n in range(last + 1):
        splash = bv.splash_frame("social_live", n / bv.FPS, font, keyword)
        block = splash.crop((0, SPLASH_FROM, bv.W, SPLASH_FROM + int((bv.H - SPLASH_TOP) / SCALE)))
        block = block.resize((int(bv.W * SCALE), int(block.height * SCALE)), Image.LANCZOS)
        dim = Image.new("RGBA", splash.size, splash.getpixel((0, 0)))
        dim.paste(block, ((bv.W - block.width) // 2, SPLASH_TOP))
        canvas = Image.alpha_composite(back, dim)
        canvas.paste(push_in(band, box, n / last, (bv.W, BAND_H)), (0, 0))
        canvas.alpha_composite(logo)
        canvas.convert("RGB").save(folder / f"{n:04d}.png", compress_level=1)


def logo_layer(path):
    """The logo with a soft dark halo so it reads on any shot."""
    layer = Image.new("RGBA", (bv.W, bv.H), (0, 0, 0, 0))
    if path:
        logo = Image.open(path).convert("RGBA")
        logo = logo.resize((LOGO_W, round(logo.height * LOGO_W / logo.width)), Image.LANCZOS)
        halo = Image.new("RGBA", layer.size, (0, 0, 0, 0))
        halo.paste((0, 0, 0, 255), LOGO_AT, logo.getchannel("A"))
        halo = halo.filter(ImageFilter.GaussianBlur(10))
        layer.alpha_composite(halo)
        layer.alpha_composite(halo)
        layer.alpha_composite(logo, LOGO_AT)
    return layer


def main(argv=None):
    ap = argparse.ArgumentParser(description="Render the 'my video is live' announcement clip.")
    ap.add_argument("source")
    ap.add_argument("--at", type=float, required=True, help="source second of the frame")
    ap.add_argument("--keyword", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seconds", type=float, default=7.0)
    ap.add_argument("--crop", help="X:Y:W:H in the source, 4:3; default: centred, full height")
    ap.add_argument("--logo", help="PNG with transparency, placed top left")
    a = ap.parse_args(argv)
    low = rights_gate.hd_error(Path(a.source))
    if low:
        print(f"ANNOUNCE FAIL {low}")
        return 1
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="rss_announce_") as tmp:
        tmp = Path(tmp)
        shot = still(a.source, a.at, tmp)
        side = shot.height * 4 // 3
        box = [int(v) for v in a.crop.split(":")] if a.crop else [(shot.width - side) // 2, 0, side, shot.height]
        frames(tmp, a.seconds, a.keyword, bv.find_font_path(), shot, box, logo_layer(a.logo))
        bv.make_splash_audio("social_live", tmp / "fx.wav", a.seconds, a.keyword)
        end = a.seconds - 0.6
        graph = (
            f"[2:a]aresample={bv.AR},aformat=channel_layouts=stereo,volume=0.5,afade=t=out:st={end}:d=0.6[music];"
            f"[1:a]aresample={bv.AR},aformat=channel_layouts=stereo[fx];"
            "[music][fx]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]"
        )
        bv.run_ffmpeg(["-framerate", str(bv.FPS), "-i", str(tmp / "%04d.png"), "-i", str(tmp / "fx.wav"),
                       "-ss", str(max(0.0, a.at - 2)), "-t", str(a.seconds), "-i", a.source,
                       "-filter_complex", graph, "-map", "0:v", "-map", "[a]", "-t", str(a.seconds),
                       "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "19", "-profile:v", "high",
                       "-c:a", "aac", "-b:a", "160k", "-ar", str(bv.AR), "-movflags", "+faststart", a.out],
                      "announcement")
    print(f"ANNOUNCE OK {a.out}: {bv.media_duration(a.out):.1f}s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
