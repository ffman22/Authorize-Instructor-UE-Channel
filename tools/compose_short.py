#!/usr/bin/env python3
"""Final Short from the vertical camera cut: result-first hook, banner, captions, splash.

  compose_short.py videos/<id>/cuts.json [--out out/<id>.mp4]

Run tools/vertical_camera.py first (writes out/check/<id>-vertical.mp4). Text comes from cuts.json "overlay":
  banner   top text for the whole cut
  credits  [[start, end, line1, line2]]
  music    {file, start, low, mid, high} royalty free bed: low under voice, high over speed-ups
  broll    [{at, end, file, start}] cut-away clips under the text
  hook     [[start, end], ...] seconds the finished-result image covers the picture
  words    [[word, start_s], ...] spoken words; shown 1-2 at a time as captions
The splash is the manifest's cta (rights gate runs first). Own footage only; nothing is uploaded here.
"""
import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_video as bv  # noqa: E402
import rights_gate  # noqa: E402
import vertical_camera as vc  # noqa: E402

ROOT = bv.REPO_ROOT
GOLD, WHITE, BLACK = (255, 204, 0, 255), (255, 255, 255, 255), (0, 0, 0, 255)
GOLD_WORDS = {"gold", "alias", "spiderweb", "transition", "transitions", "unreal", "conduits", "ue5"}
CAPTION_Y, CAPTION_SIZE = 1450, 92


def text_png(lines, path, font_path):
    """Transparent 1080x1920 PNG; lines = [(text, size, y, color)] centred."""
    img = Image.new("RGBA", (bv.W, bv.H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for text, size, y, color in lines:
        font = bv.load_font(size, font_path)
        stroke = max(4, size // 12)
        while bv.text_w(d, text, font, stroke) > bv.W - 100 and size > 30:
            size -= 4
            font, stroke = bv.load_font(size, font_path), max(4, size // 12)
        d.text(((bv.W - bv.text_w(d, text, font, stroke)) // 2, y), text, font=font, fill=color,
               stroke_width=stroke, stroke_fill=BLACK)
    img.save(path)
    return path


def caption_groups(words, end):
    """Group the spoken words two at a time (breaking at sentence ends); each shows until the next starts."""
    groups, cur = [], []
    for w, t in words:
        cur.append((w, t))
        if len(cur) == 2 or w.rstrip().endswith(("?", ".", ":")):
            groups.append(cur)
            cur = []
    if cur:
        groups.append(cur)
    out = []
    for i, g in enumerate(groups):
        start = g[0][1]
        nxt = groups[i + 1][0][1] if i + 1 < len(groups) else end
        out.append((" ".join(x[0] for x in g), start, min(nxt, start + 1.6)))
    return out


def issue_clip(src, issue, path):
    """Moving background of the problem shot: the take itself, blurred and dark, with the graph sharp in a card."""
    cmd = []
    for ss, t in issue["source"]:
        cmd += ["-ss", f"{ss}", "-t", f"{t}", "-i", str(src)]
    n = len(issue["source"])
    parts = "".join(f"[{i}:v]fps={bv.FPS},setpts=PTS-STARTPTS[s{i}];" for i in range(n))
    cat = "".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[c]"
    x0, y0, x1, y1 = issue["card_crop"]
    cx, cy, cw = issue.get("card", [75, 310, 930])
    graph = (f";[c]split[bg][fg];[bg]scale={bv.W}:{bv.H}:force_original_aspect_ratio=increase,crop={bv.W}:{bv.H},"
             f"gblur=sigma=26,eq=brightness=-0.12:saturation=1.35[bgb];[fg]crop={x1 - x0}:{y1 - y0}:{x0}:{y0},scale={cw}:-1,"
             f"eq=saturation=1.4:brightness=0.04[card];[bgb][card]overlay={cx}:{cy},format=yuv420p[v]")
    bv.run_ffmpeg([*cmd, "-filter_complex", parts + cat + graph, "-map", "[v]", "-an", "-r", str(bv.FPS),
                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", str(path)], "issue background")
    return path


def issue_png(issue, path, font_path):
    """Owner's cut-out photo (sticker outline) at the bottom and the problem text, tilted; transparent."""
    from PIL import ImageFilter
    img = Image.new("RGBA", (bv.W, bv.H), (0, 0, 0, 0))
    photo = Image.open(ROOT / issue["image"]).convert("RGBA")
    pw = 960
    photo = photo.resize((pw, round(photo.height * pw / photo.width)), Image.LANCZOS)
    x, y = (bv.W - pw) // 2 + 20, bv.H - photo.height + 70
    outline = photo.getchannel("A").filter(ImageFilter.MaxFilter(31)).filter(ImageFilter.GaussianBlur(2))
    shadow = Image.new("RGBA", photo.size, (0, 0, 0, 170))
    shadow.putalpha(outline.point(lambda v: int(v * 0.6)).filter(ImageFilter.GaussianBlur(14)))
    img.alpha_composite(shadow, (x + 8, y + 14))
    white = Image.new("RGBA", photo.size, (255, 255, 255, 255))
    white.putalpha(outline)
    img.alpha_composite(white, (x, y))
    img.alpha_composite(photo, (x, y))

    def block(lines, angle):
        t = Image.new("RGBA", (1500, 700), (0, 0, 0, 0))
        d = ImageDraw.Draw(t)
        yy = 20
        for text, size, style in lines:
            font = bv.load_font(size, font_path)
            stroke = max(7, size // 10)
            w = bv.text_w(d, text, font, stroke)
            d.text(((1500 - w) // 2, yy), text, font=font, fill=GOLD if style == "gold" else WHITE,
                   stroke_width=stroke, stroke_fill=BLACK)
            yy += int(size * 1.1)
        t = t.crop(t.getbbox()).rotate(angle, expand=True, resample=Image.BICUBIC)
        return t if t.width <= 1020 else t.resize((1020, round(t.height * 1020 / t.width)), Image.LANCZOS)

    for lines, angle, top in issue["blocks"]:
        t = block([tuple(x) for x in lines], angle)
        img.alpha_composite(t, ((bv.W - t.width) // 2, top))
    img.save(path)
    return path


def music_track(cuts, dur, path):
    """Music bed (royalty free, own file) mixed in as a wav: quiet under the voice, a bit louder over the
    speed-ups, in between over silent gaps. Levels are LUFS of the music itself, the voice sits near -28."""
    cfg = cuts["overlay"]["music"]
    low, mid, high = cfg.get("low", -47), cfg.get("mid", -43), cfg.get("high", -39)
    rate = 1000
    target = np.full(int(dur * rate) + 1, float(mid))
    holds = {int(k): v for k, v in cuts.get("holds", {}).items()}
    pos = 0.0
    for sg in cuts["segments"]:
        length = (sg["end"] - sg["start"]) / sg["speed"]
        if sg["speed"] > 1:
            target[int(pos * rate):int((pos + length + holds.get(sg["n"], 0)) * rate)] = high
        elif not sg["muted"]:
            target[int(pos * rate):int((pos + length) * rate)] = low
        pos += length + holds.get(sg["n"], 0)
    for c in cuts["retake"]["clips"]:
        a = c["at_final_s"]
        target[int(a * rate):int((a + c["retake_s"][1] - c["retake_s"][0]) * rate)] = low
    k = int(0.35 * rate)  # glide between levels
    smooth = np.convolve(np.pad(target, (k, k), mode="edge"), np.ones(k) / k, mode="same")[k:-k]
    raw = bv.run_ffmpeg  # noqa: F841 (kept for symmetry with other helpers)
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(cfg.get("start", 0)), "-t", f"{dur:.3f}", "-i",
                          str(ROOT / cfg["file"]), "-ac", "2", "-ar", "48000", "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(pcm, np.float32).reshape(-1, 2)
    music_lufs = cfg.get("lufs", -13.1)  # measured with ebur128 on the file
    db = np.interp(np.arange(len(audio)) / 48000, np.arange(len(smooth)) / rate, smooth) - music_lufs
    gain = 10 ** (db / 20)
    fade = np.clip(np.arange(len(audio)) / (48000 * 1.5), 0, 1)  # 1.5 s fade in
    tail = cfg.get("fade_out", 2.4)  # smooth blend-out, silent before the splash starts
    left = np.clip((len(audio) / 48000 - np.arange(len(audio)) / 48000) / tail, 0, 1)
    out_fade = np.sin(left * np.pi / 2) ** 2
    out = (audio * gain[:, None] * fade[:, None] * out_fade[:, None]).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", "48000", "-ac", "2", "-i", "-", str(path)],
                   input=out.tobytes(), check=True)
    return path


def result_png(image, path):
    """The finished-result screenshot laid out like the full framing: graph filling the width, top left free."""
    im = Image.open(ROOT / image).convert("RGB")
    frame = np.asarray(im)
    box = (387.0, -123.0, 1287.0, 1477.0)   # scale 1.2: graph about as tall as the full framing
    clip = (0, 377, im.width, 1427)
    vc.compose(frame, box, clip).save(path)
    return path


def compose(cuts, vertical, out_mid, tmp):
    font = bv.find_font_path()
    ov = cuts["overlay"]
    dur = bv.media_duration(vertical)
    inputs, chain = ["-i", str(vertical)], []
    n = 1

    def add(png, enable, fade_out=None, pre=None, source=None):
        nonlocal n
        inputs.extend(source or ["-loop", "1", "-framerate", str(bv.FPS), "-t", f"{dur:.3f}", "-i", str(png)])
        chain.append((n, enable, fade_out, pre))
        n += 1

    for b in ov.get("broll", []):  # cut-away clips (own work) under the text: cover-fill 9:16, no sound
        length = b["end"] - b["at"]
        add(None, f"between(t,{b['at']},{b['end'] - 0.001})",
            pre=f"fps={bv.FPS},scale={bv.W}:{bv.H}:force_original_aspect_ratio=increase,crop={bv.W}:{bv.H},"
                f"setsar=1,format=rgba,setpts=PTS-STARTPTS+{b['at']}/TB",
            source=["-ss", f"{b['start']:.3f}", "-t", f"{length:.3f}", "-i", str(ROOT / b["file"])])

    hook = result_png(cuts["result_image"], tmp / "result.png")
    for a, b in ov.get("hook", []):
        add(hook, f"between(t,{a},{b})", fade_out=(b - 0.25, 0.25))
    issue = ov.get("issue")
    if issue:
        a_, b_ = issue["at"], issue["end"]
        fade = (f"format=rgba,fade=t=in:st={a_}:d=0.15:alpha=1,fade=t=out:st={b_ - 0.15}:d=0.15:alpha=1")
        clip = issue_clip(ROOT / cuts["source"], issue, tmp / "issue_bg.mp4")
        add(None, f"gte(t,{a_})*lt(t,{b_})", pre=f"setpts=PTS-STARTPTS+{a_}/TB,{fade}",
            source=["-i", str(clip)])
        add(issue_png(issue, tmp / "issue.png", font), f"gte(t,{a_})*lt(t,{b_})", pre=fade)
    banner = text_png([(ov["banner"], 84, 250, GOLD)], tmp / "banner.png", font)
    add(banner, f"between(t,0,{dur:.3f})")
    for k, (a, b, l1, l2, *l3) in enumerate(ov.get("credits", [])):
        lines = [(l1, 58, 380, WHITE), (l2, 40, 455, WHITE if l3 else GOLD)]
        if l3:  # the word to highlight (GOLD), large and gold
            lines.append((l3[0], 104, 500, GOLD))
        add(text_png(lines, tmp / f"cred{k}.png", font), f"gte(t,{a})*lt(t,{b})")
    issue = ov.get("issue")
    for k, (text, a, b) in enumerate(caption_groups(ov["words"], dur)):
        if issue and issue["at"] - 0.05 <= a < issue["end"]:
            continue
        big = text.strip(".,?:!").lower() == "gold"
        gold = any(w.strip(".,?:!").lower() in GOLD_WORDS for w in text.split())
        add(text_png([(text.upper(), CAPTION_SIZE + 40 if big else CAPTION_SIZE, CAPTION_Y - 20 if big else CAPTION_Y,
                       GOLD if gold else WHITE)], tmp / f"cap{k}.png", font),
            f"gte(t,{a:.2f})*lt(t,{b:.2f})")
    graph, last = [], "[0:v]"
    for i, (idx, enable, fade_out, pre) in enumerate(chain):
        src = f"[{idx}:v]"
        if pre:
            graph.append(f"[{idx}:v]{pre}[p{idx}]")
            src = f"[p{idx}]"
        if fade_out:
            graph.append(f"[{idx}:v]format=rgba,fade=t=out:st={fade_out[0]:.3f}:d={fade_out[1]:.2f}:alpha=1[f{idx}]")
            src = f"[f{idx}]"
        graph.append(f"{last}{src}overlay=0:0:format=auto:enable='{enable}'[o{i}]")
        last = f"[o{i}]"
    graph_str = ";".join(graph)
    cmd = [*inputs, "-filter_complex", graph_str + f";{last}format=yuv420p[v]",
           "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "copy",
           "-t", f"{dur:.3f}", str(out_mid)]
    bv.run_ffmpeg(cmd, "compose overlays")
    return dur


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cuts", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--splash", help="override cta.type, e.g. social_series for TikTok and Facebook")
    args = ap.parse_args()
    try:
        cuts_path = args.cuts.resolve(strict=True)
        folder = cuts_path.parent
        cuts = json.loads(cuts_path.read_text(encoding="utf-8"))
        manifest = folder / "manifest.json"
        ok, mf, errors, _ = rights_gate.run(manifest, check_files=False)
        if not ok:
            sys.exit(f"REFUSED: rights gate failed ({len(errors)} errors)")
        vertical = ROOT / "out" / "check" / f"{folder.name}-vertical.mp4"
        out = args.out or ROOT / "out" / f"{folder.name}.mp4"
        font = bv.find_font_path()
        with tempfile.TemporaryDirectory(prefix="rss_compose_") as t:
            tmp = Path(t)
            mid = tmp / "mid.mp4"
            dur = compose(cuts, vertical, mid, tmp)
            if cuts["overlay"].get("music"):
                bed = music_track(cuts, dur, tmp / "music.wav")
                mixed = tmp / "mid_music.mp4"
                bv.run_ffmpeg(["-i", str(mid), "-i", str(bed), "-filter_complex",
                               "[0:a][1:a]amix=inputs=2:normalize=0:duration=first[a]", "-map", "0:v", "-map", "[a]",
                               "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", str(mixed)], "mix music")
                mid = mixed
            cta = mf.get("cta") or {}
            kind, keyword = args.splash or cta.get("type", "soon"), cta.get("keyword") or bv.KEYWORD
            frames = bv.make_splash_frames(kind, tmp / "splash", font, bv.CTA_SECONDS, keyword)
            sfx = tmp / "splash.wav"
            bv.make_splash_audio(kind, sfx, bv.CTA_SECONDS, keyword)
            blank = tmp / "blank.png"
            Image.new("RGBA", (bv.W, bv.H), (0, 0, 0, 0)).save(blank)
            if dur + bv.CTA_SECONDS > 60:
                sys.exit(f"cut plus splash is {dur + bv.CTA_SECONDS:.1f} s, over 60 s")
            out.parent.mkdir(parents=True, exist_ok=True)
            bv.render_cut(mid, blank, 0.0, dur, out, frames, bv.CTA_SECONDS, sfx, bv.FADE_SECONDS, mf.get("loudness"))
        print(f"short {bv.media_duration(out):.1f} s -> {out}")
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
