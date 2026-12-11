#!/usr/bin/env python3
"""Companion Short of a devlog: game window on the game's art, hook words, captions, end splash.

  compose_devlog_short.py videos/<id>/cuts.json [--splash social_full] [--out out/<name>.mp4]

cuts.json:
  art, logo   background picture and transparent logo
  window      "w:h:x:y" of the game inside the capture
  badge       text under the logo
  parts       [{file, in, out, speed?, voice?: audio file}]  played in order
  tail        {file, in, out}  gameplay under the end splash, blurred (instead of a frozen last frame)
  texts       [[start_s, end_s, "big" | "caption", text]]    output timeline, under the game window
  music       {file, alone, under}
  cover       {out, lines: [..]}                             1080x1920 cover written with the video
The splash is the manifest's cta (build_video's animation). The rights gate runs first. Nothing is uploaded.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_video as bv  # noqa: E402
import rights_gate  # noqa: E402

ROOT = bv.REPO_ROOT
W, H, FPS = bv.W, bv.H, bv.FPS
WINDOW_Y, WINDOW_H, TEXT_Y = 600, 608, 1250
CYAN, WHITE, GOLD, BLACK = (90, 220, 255, 255), (255, 255, 255, 255), (255, 204, 0, 255), (0, 0, 0, 255)


def ff(args):
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], capture_output=True, text=True, cwd=ROOT)
    if r.returncode != 0:
        sys.exit(f"ffmpeg failed: {r.stderr.strip()[-800:]}")


def centred(d, y, text, size, color, font, stroke=6):
    f = bv.load_font(size, font)
    while bv.text_w(d, text, f, stroke) > W - 80 and size > 30:
        size -= 4
        f = bv.load_font(size, font)
    d.text(((W - bv.text_w(d, text, f, stroke)) // 2, y), text, font=f, fill=color,
           stroke_width=stroke, stroke_fill=BLACK)


def art_cover(path, focus=0.27):
    """The art scaled to the full height, cropped around the character."""
    art = Image.open(ROOT / path).convert("RGBA")
    art = art.resize((round(art.width * H / art.height), H), Image.LANCZOS)
    x = max(0, min(art.width - W, round(art.width * focus) - W // 2))
    return art.crop((x, 0, x + W, H))


def paste_logo(img, path, width, y):
    logo = Image.open(ROOT / path).convert("RGBA")
    logo = logo.resize((width, round(width * logo.height / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, ((W - width) // 2, y))


def background(cuts, font, path):
    img = ImageEnhance.Brightness(art_cover(cuts["art"]).filter(ImageFilter.GaussianBlur(14))).enhance(0.55)
    paste_logo(img, cuts["logo"], 880, 150)
    centred(ImageDraw.Draw(img), 505, cuts["badge"], 54, CYAN, font)
    img.convert("RGB").save(path)


def cover(cuts, font, path):
    # logo on navy at the top, character below it, so the logo never sits on the face
    img = Image.new("RGBA", (W, H), (11, 14, 40, 255))
    art = Image.open(ROOT / cuts["art"]).convert("RGBA")
    art = art.resize((round(art.width * 1320 / art.height), 1320), Image.LANCZOS)
    x = max(0, round(art.width * 0.27) - W // 2)
    art = art.crop((x, 0, x + W, 1320))
    fade = Image.linear_gradient("L").resize((W, 180))
    alpha = Image.new("L", art.size, 255)
    alpha.paste(fade, (0, 0))
    art.putalpha(alpha)
    img.alpha_composite(art, (0, H - 1320))
    shade = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(shade).rectangle((0, 1220, W, H), fill=(8, 10, 32, 170))
    img.alpha_composite(shade)
    paste_logo(img, cuts["logo"], 860, 260)
    d = ImageDraw.Draw(img)
    for i, line in enumerate(cuts["cover"]["lines"]):
        centred(d, 1245 + i * 136 - (6 if i else 0), line, 130 if i else 92, GOLD if not i else WHITE, font, 10)
    path.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(path, quality=92)


def text_png(kind, text, path, font):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if kind == "big":
        lines = text.split("|")
        centred(d, TEXT_Y, lines[0], 120, WHITE, font, 10)
        for i, line in enumerate(lines[1:]):
            centred(d, TEXT_Y + 150 + i * 70, line, 56, CYAN, font)
    else:
        f = bv.load_font(62, font)
        for i, line in enumerate(bv.wrap_words(d, text.split(), f, 6, W - 160)):
            centred(d, TEXT_Y + i * 86, line, 62, WHITE, font)
    img.save(path)


def render_part(part, window, bg, path):
    speed = part.get("speed", 1)
    length = (part["out"] - part["in"]) / speed
    args = ["-ss", str(part["in"]), "-t", str(part["out"] - part["in"]), "-i", part["file"],
            "-loop", "1", "-framerate", str(FPS), "-i", str(bg)]
    if part.get("voice"):
        args += ["-i", part["voice"]]
        audio = "[2:a]highpass=f=70,loudnorm=I=-16:TP=-1.5,adelay=300:all=1,apad"
    else:
        args += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        audio = "[2:a]anull"
    graph = (f"[0:v]setpts=(PTS-STARTPTS)/{speed},crop={window},scale={W}:{WINDOW_H}:flags=lanczos,fps={FPS}[g];"
             f"[1:v][g]overlay=0:{WINDOW_Y}:shortest=1,format=yuv420p[v];"
             f"{audio},aresample=48000,aformat=channel_layouts=stereo[a]")
    ff([*args, "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-t", f"{length:.3f}", "-c:v", "libx264",
        "-preset", "veryfast", "-crf", "15", "-c:a", "pcm_s16le", str(path)])
    return length


def main():
    ap = argparse.ArgumentParser(description="Assemble the companion Short of a devlog.")
    ap.add_argument("cuts")
    ap.add_argument("--splash", help="override cta.type, e.g. social_full for Instagram and TikTok")
    ap.add_argument("--out")
    a = ap.parse_args()
    cuts_path = Path(a.cuts).resolve()
    ok, manifest, *_ = rights_gate.run(cuts_path.parent / "manifest.json", check_files=True)
    if not ok:
        return 1
    cuts = json.loads(cuts_path.read_text(encoding="utf-8"))
    for part in cuts["parts"]:
        low = rights_gate.hd_error(ROOT / part["file"])
        if low:
            sys.exit(f"below HD: {low}")
    cta = manifest.get("cta") or {}
    kind, keyword = a.splash or cta.get("type", "full"), cta.get("keyword", bv.KEYWORD)
    out = ROOT / (a.out or f"out/{manifest['id']}.mp4")
    font = bv.find_font_path()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        bg = tmp / "bg.png"
        background(cuts, font, bg)
        total, names, spoken = 0.0, [], []
        for i, part in enumerate(cuts["parts"]):
            name = tmp / f"part{i}.mov"
            length = render_part(part, cuts["window"], bg, name)
            if part.get("voice"):
                spoken.append((total, total + length))
            total += length
            names.append(f"file '{name.as_posix()}'")
        # tail: gameplay that keeps moving, blurred, under the end splash (no frozen frame)
        if cuts.get("tail"):
            name = tmp / "tail.mov"
            render_part(cuts["tail"], cuts["window"], bg, name)
            names.append(f"file '{name.as_posix()}'")
        (tmp / "list.txt").write_text("\n".join(names), encoding="utf-8")
        joined = tmp / "joined.mov"
        ff(["-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", str(joined)])
        end = total + bv.CTA_SECONDS
        frames = bv.make_splash_frames(kind, tmp / "splash", font, bv.CTA_SECONDS, keyword)
        sfx = tmp / "splash.wav"
        bv.make_splash_audio(kind, sfx, bv.CTA_SECONDS, keyword)

        args = ["-i", str(joined)]
        if cuts.get("tail"):
            graph = [f"[0:v]gblur=sigma=24:enable='gte(t,{total})'[v0]"]
        else:
            graph = [f"[0:v]tpad=stop_mode=clone:stop_duration={bv.CTA_SECONDS}[v0]"]
        last = "v0"
        for i, (start, stop, style, text) in enumerate(cuts["texts"], 1):
            png = tmp / f"text{i}.png"
            text_png(style, text, png, font)
            args += ["-i", str(png)]
            graph.append(f"[{last}][{i}:v]overlay=0:0:enable='between(t,{start},{stop})'[v{i}]")
            last = f"v{i}"
        n = len(cuts["texts"]) + 1
        music = cuts["music"]
        args += ["-framerate", str(FPS), "-i", str(frames), "-i", str(sfx), "-stream_loop", "-1", "-i", music["file"]]
        graph.append(f"[{n}:v]setpts=PTS-STARTPTS+{total}/TB[s];"
                     f"[{last}][s]overlay=0:0:eof_action=repeat:enable='gte(t,{total})'[v]")
        duck = "+".join(f"between(t,{s:.2f},{e:.2f})" for s, e in spoken) or "0"
        graph.append(f"[{n + 2}:a]loudnorm=I=-16,aresample=48000,atrim=0:{end},"
                     f"volume='if(gt({duck},0),{music['under']},{music['alone']})':eval=frame[m];"
                     f"[{n + 1}:a]aresample=48000,adelay={int(total * 1000)}:all=1,apad,atrim=0:{end}[x];"
                     f"[0:a]apad,atrim=0:{end}[vo];"
                     "[vo][m][x]amix=inputs=3:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
        out.parent.mkdir(exist_ok=True)
        ff([*args, "-filter_complex", ";".join(graph), "-map", "[v]", "-map", "[a]", "-t", f"{end:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)])
        cover(cuts, font, ROOT / cuts["cover"]["out"])
    print(f"SHORT OK {out.relative_to(ROOT)}: {end:.1f} s, splash {kind}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
