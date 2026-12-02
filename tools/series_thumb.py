#!/usr/bin/env python3
"""Vertical cover for a series Short in the owner's template layout: title, graph card, cut-out photo, watermark.

  series_thumb.py videos/<id>/cuts.json [--out out/thumbs/<id>-brand.jpg]

Reads cuts.json "thumbnail": {frame, card_crop, image, lines}. Background is a frame of the take, blurred;
title position and watermark come from channel_thumbs.py (the owner's editable template).
Writes <id>-brand.jpg, the name approval.py and the uploader read: keep the id out of data/brand/thumbs.json.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_video as bv  # noqa: E402
import channel_thumbs as ct  # noqa: E402
import rights_gate  # noqa: E402

ROOT = bv.REPO_ROOT
W, H = 1080, 1920


def grab(src, t):
    out = ROOT / "out" / "check" / "thumb_frame.png"
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(src), "-frames:v", "1", str(out)], check=True)
    return Image.open(out).convert("RGB")


def build(cuts, out):
    cfg = cuts["thumbnail"]
    src = rights_gate.resolve_clip_path(cuts["source"])
    frame = grab(src, cfg["frame_at"])
    k = max(W / frame.width, H / frame.height)
    bg = frame.resize((round(frame.width * k), round(frame.height * k)), Image.LANCZOS)
    bg = bg.crop(((bg.width - W) // 2, (bg.height - H) // 2, (bg.width - W) // 2 + W, (bg.height - H) // 2 + H))
    bg = ImageEnhance.Brightness(ImageEnhance.Color(bg.filter(ImageFilter.GaussianBlur(26))).enhance(1.4)).enhance(0.6)
    canvas = bg.convert("RGBA")

    x0, y0, x1, y1 = cfg["card_crop"]
    cw, cx, cy = cfg["card"][2], cfg["card"][0], cfg["card"][1]
    card = frame.crop((x0, y0, x1, y1))
    card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
    card = ImageEnhance.Brightness(ImageEnhance.Color(card).enhance(1.5)).enhance(1.2)
    mask = Image.new("L", card.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=36, fill=255)
    shadow = Image.new("RGBA", (card.width + 80, card.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rounded_rectangle((40, 50, card.width + 40, card.height + 50), radius=36, fill=(0, 0, 0, 180))
    canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(18)), (cx - 40, cy - 40))
    canvas.paste(card, (cx, cy), mask)

    if cfg.get("photo"):  # optional cut-out photo
        photo = Image.open(ROOT / cfg["image"]).convert("RGBA")
        pw = cfg["photo"][2]
        photo = photo.resize((pw, round(photo.height * pw / photo.width)), Image.LANCZOS)
        px, py = cfg["photo"][0], cfg["photo"][1]
        # soft right and bottom edges: the cut-out ends at the frame edge, so it must not show a straight cut
        import numpy as np
        a = np.asarray(photo.getchannel("A")).astype(float)
        fr, fb = cfg.get("fade_right", 150), cfg.get("fade_bottom", 150)
        a[:, -fr:] *= np.linspace(1, 0, fr)[None, :]
        a[-fb:, :] *= np.linspace(1, 0, fb)[:, None]
        photo.putalpha(Image.fromarray(a.astype("uint8")))
        outline = photo.getchannel("A").point(lambda v: int(255 * (v / 255) ** 3)).filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(2))
        sh = Image.new("RGBA", photo.size, (0, 0, 0, 170))
        sh.putalpha(outline.point(lambda v: int(v * 0.6)).filter(ImageFilter.GaussianBlur(14)))
        canvas.alpha_composite(sh, (px + 8, py + 14))
        white = Image.new("RGBA", photo.size, (255, 255, 255, 255))
        white.putalpha(outline)
        canvas.alpha_composite(white, (px, py))
        canvas.alpha_composite(photo, (px, py))

    # title in the template position: cap top of the first line at y 398
    font = bv.load_font(ct.SHORT_TITLE_SIZE, bv.find_font_path())
    top = ct.SHORT_TITLE_CAP_TOP - ImageDraw.Draw(canvas).textbbox((0, 0), cfg["lines"][0], font=font)[1]
    rgb = canvas.convert("RGB")
    ct.text_lines(rgb, cfg["lines"], (W - ct.SHORT_TITLE_WIDTH) // 2, top, ct.SHORT_TITLE_WIDTH,
                  ct.SHORT_TITLE_SIZE, center=True)
    if cfg.get("series"):  # series name above the title, same look as the banner in the video
        d = ImageDraw.Draw(rgb)
        f = bv.load_font(cfg.get("series_size", 84), bv.find_font_path())
        w = bv.text_w(d, cfg["series"], f, 7)
        d.text(((W - w) // 2, cfg.get("series_y", 250)), cfg["series"], font=f, fill=(255, 204, 0), stroke_width=7,
               stroke_fill=(0, 0, 0))
    canvas = rgb.convert("RGBA")
    if cfg.get("watermark", True):  # owner's watermark, bottom right (off when his photo is on the cover)
        canvas.alpha_composite(ct.template_layer(ct.LAYER_WATERMARK))
    out.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(out, quality=92)
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cuts", type=Path)
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    try:
        path = args.cuts.resolve(strict=True)
        cuts = json.loads(path.read_text(encoding="utf-8"))
        out = args.out or ROOT / "out" / "thumbs" / f"{path.parent.name}-brand.jpg"
        print(f"THUMB OK {build(cuts, out).relative_to(ROOT)}")
    except (OSError, KeyError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
