#!/usr/bin/env python3
"""Nightfall District devlog thumbnail (1280x720) on the approved devlog 1 layout.

  nightfall_thumb.py --n 2 --top "SAVE ROOM" --big "IN UEFN" [--out out/thumbs/nightfall-devlog-02-brand.jpg]

Background (character, city, Pro Bootcamp badge) and logo come from data/brand/nightfall/; text is drawn here.
"""
import argparse
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
W, H = 1280, 720


def text_layer(text, size, top_rgb, bot_rgb, stroke, skew=0.18):
    font = ImageFont.truetype("C:/Windows/Fonts/impact.ttf", size)
    box = font.getbbox(text, stroke_width=stroke)
    w, h = box[2] + stroke * 2 + 40, box[3] + stroke * 2 + 20
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).text((stroke + 20, stroke + 6), text, font=font, fill=255)
    outline = Image.new("L", (w, h), 0)
    ImageDraw.Draw(outline).text((stroke + 20, stroke + 6), text, font=font, fill=255, stroke_width=stroke)
    grad = Image.new("RGB", (w, h))
    gd = ImageDraw.Draw(grad)
    for y in range(h):
        k = y / h
        gd.line([(0, y), (w, y)], fill=tuple(int(top_rgb[i] * (1 - k) + bot_rgb[i] * k) for i in range(3)))
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    shadow.putalpha(outline.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.8)))
    layer.alpha_composite(shadow, (6, 8))
    dark = Image.new("RGBA", (w, h), (18, 8, 50, 255))
    dark.putalpha(outline)
    layer.alpha_composite(dark)
    fill = grad.convert("RGBA")
    fill.putalpha(mask)
    layer.alpha_composite(fill)
    return layer.transform(layer.size, Image.AFFINE, (1, skew, -skew * h / 2, 0, 1, 0), Image.BICUBIC)


def paste_center(base, layer, cx, y):
    base.alpha_composite(layer, (int(cx - layer.width / 2), int(y)))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", required=True)
    ap.add_argument("--top", required=True)
    ap.add_argument("--big", required=True)
    ap.add_argument("--out")
    a = ap.parse_args()
    out = Path(a.out) if a.out else ROOT / "out" / "thumbs" / f"nightfall-devlog-{int(a.n):02d}-brand.jpg"
    bg = Image.open(ROOT / "data/brand/nightfall/nightfall-background.webp").convert("RGBA").resize((W, H), Image.LANCZOS)
    logo = Image.open(ROOT / "data/brand/nightfall/nightfall-logo-alpha.png").convert("RGBA")
    lw = 400
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    bg.alpha_composite(logo, (W - lw - 38, 22))
    cx = 985
    paste_center(bg, text_layer(f"DEVLOG #{a.n}", 52, (255, 245, 200), (255, 200, 90), 5), cx, 196)
    paste_center(bg, text_layer(a.top, 92, (110, 215, 255), (45, 120, 240), 7), cx, 252)
    paste_center(bg, text_layer(a.big, 152, (255, 150, 235), (190, 70, 235), 9), cx, 352)
    out.parent.mkdir(parents=True, exist_ok=True)
    bg.convert("RGB").save(out, quality=93)
    print(out)


if __name__ == "__main__":
    main()
