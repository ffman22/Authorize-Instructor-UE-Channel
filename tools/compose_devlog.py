#!/usr/bin/env python3
"""Assemble a 16:9 devlog from the owner's clips: trims, punch-in, voice, labels, music, end card.

  compose_devlog.py videos/<id>/cuts.json      writes out/<id>.mp4

cuts.json:
  parts    [{file, in, out (or segments [[in, out, file?]]), blur?, speed?, fade_in?, fade_out?, crop?: "w:h:x:y", voice?: "own" | {file, delay}}]  played in order
  labels   [[start_s, end_s, title, subtitle]]   lower-left text, output timeline
  hooks    [[start_s, end_s, line1, line2?]]      big text at the top
  topic_list {start, title, logo, items: [[t, text, detail]]}  items appear one by one
  captions [[start_s, end_s, text]]               subtitles; labels move to the top meanwhile
  end_scene {start, background?, logo, keyword}  last screen with comment and Subscribe animations (no background: over the video)
  images   [[start_s, end_s, image]]             full screen picture over the video
  music    {file, alone, under, from?, factor?}  linear gain without and with voice; scaled by factor from 'from'
  end_card {image, start, lines: [..]}           full screen from start to the end
The rights gate runs first. Nothing is uploaded here.
"""
import argparse
import json
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_video as bv  # noqa: E402
import rights_gate  # noqa: E402

ROOT = bv.REPO_ROOT
W, H, FPS = 1920, 1080, 30
CYAN, WHITE, BLACK = (90, 220, 255, 255), (255, 255, 255, 255), (0, 0, 0, 255)


def ff(args):
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], capture_output=True, text=True, cwd=ROOT)
    if r.returncode != 0:
        sys.exit(f"ffmpeg failed: {r.stderr.strip()[-800:]}")


def render_part(part, path):
    segments = part.get("segments") or [[part["in"], part["out"]]]
    speed = part.get("speed", 1)
    swap = part.get("swap")  # {at, file, in, extra}: after `at` s show another clip (blurred); the voice runs on
    length = sum(seg[1] - seg[0] for seg in segments) / speed + (swap["extra"] if swap else 0)
    if speed != 1 and part.get("voice"):
        sys.exit("speed is only for parts without voice")
    args = []
    for a, b, *other in segments:
        args += ["-ss", str(a), "-t", str(b - a), "-i", other[0] if other else part["file"]]
    n = len(segments)
    vf = (f"crop={part['crop']}," if part.get("crop") else "") + f"scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p"
    if part.get("blur"):
        vf += ",gblur=sigma=22,eq=brightness=-0.12:saturation=0.9"
    video = "".join(f"[{i}:v]setpts=(PTS-STARTPTS)/{speed},{vf}[s{i}];" for i in range(n))
    video += "".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[c];"
    if swap:
        args += ["-ss", str(swap["in"]), "-t", f"{length - swap['at']:.3f}", "-i", swap["file"]]
        video += (f"[c]trim=0:{swap['at']},setpts=PTS-STARTPTS[h];[{n}:v]setpts=PTS-STARTPTS,"
                  f"scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p,gblur=sigma=22,"
                  f"eq=brightness=-0.12:saturation=0.9[t];[h][t]concat=n=2:v=1:a=0")
    else:
        video += "[c]null"
    if part.get("fade_in"):
        video += f",fade=t=in:d={part['fade_in']}"
    if part.get("fade_out"):
        video += f",fade=t=out:st={length - part['fade_out']:.3f}:d={part['fade_out']}"
    video += "[v]"
    clean = "highpass=f=70,afftdn=nf=-45,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000"
    voice = part.get("voice")
    if voice == "own":
        if n > 1:
            sys.exit("voice 'own' needs a single in/out cut")
        af, src = clean + (",apad" if swap else ""), "0:a"
    elif voice:
        args += ["-i", voice["file"]]
        ms = int(voice.get("delay", 0) * 1000)
        af, src = f"{clean},adelay={ms}:all=1,apad", f"{n}:a"
    else:
        args += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
        af, src = "anull", f"{n}:a"
    ff([*args, "-filter_complex", f"{video};[{src}]{af},aformat=channel_layouts=stereo[a]",
        "-map", "[v]", "-map", "[a]", "-t", str(length), "-c:v", "libx264", "-preset", "veryfast", "-crf", "15",
        "-c:a", "pcm_s16le", str(path)])
    return length


def label_png(title, subtitle, path, font, top=850):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    big, small = bv.load_font(58, font), bv.load_font(38, font)
    width = max(bv.text_w(d, title, big, 0), bv.text_w(d, subtitle, small, 0)) + 80
    d.rounded_rectangle((60, top, 60 + width, top + 160), radius=18, fill=(10, 14, 40, 225))
    d.rectangle((60, top + 18, 70, top + 142), fill=CYAN)
    d.text((100, top + 18), title, font=big, fill=WHITE)
    d.text((100, top + 96), subtitle, font=small, fill=CYAN)
    img.save(path)


def hook_png(lines, path, font):
    """Big centred phrase above the gameplay window, with an optional smaller second line."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for i, text in enumerate(lines):
        f = bv.load_font(92 if i == 0 else 48, font)
        x = (W - bv.text_w(d, text, f, 8)) // 2
        d.text((x, 16 + i * 108), text, font=f, fill=WHITE if i == 0 else CYAN, stroke_width=8, stroke_fill=BLACK)
    img.save(path)


def list_png(topics, shown, path, font):
    """Topic list on the left, game logo on the right; the first `shown` items are visible."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    logo = Image.open(ROOT / topics["logo"]).convert("RGBA")
    logo = logo.resize((760, round(760 * logo.height / logo.width)), Image.LANCZOS)
    img.alpha_composite(logo, (1100, (H - logo.height) // 2))
    d.text((100, 90), topics["title"], font=bv.load_font(86, font), fill=CYAN, stroke_width=6, stroke_fill=BLACK)
    big, small = bv.load_font(48, font), bv.load_font(34, font)
    for i, (_, text, detail) in enumerate(topics["items"][:shown]):
        y = 240 + i * 138
        d.rounded_rectangle((100, y, 1060, y + 118), radius=16, fill=(10, 14, 40, 215))
        d.rectangle((100, y + 16, 110, y + 102), fill=CYAN)
        d.text((140, y + 10), text, font=big, fill=WHITE)
        d.text((140, y + 70), detail, font=small, fill=CYAN)
    img.save(path)


def caption_png(text, path, font):
    """Subtitle at the bottom centre, up to two lines on a dark box."""
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    f = bv.load_font(46, font)
    lines = bv.wrap_words(d, text.split(), f, 0, 1400)
    top = 1050 - 62 * len(lines) - 24
    width = max(bv.text_w(d, line, f, 0) for line in lines) + 64
    d.rounded_rectangle(((W - width) // 2, top, (W + width) // 2, 1050), radius=16, fill=(0, 0, 0, 200))
    for i, line in enumerate(lines):
        d.text(((W - bv.text_w(d, line, f, 0)) // 2, top + 10 + i * 62), line, font=f, fill=WHITE)
    img.save(path)


def end_scene(spec, seconds, folder, font, offset=0.0):
    """Frames and sounds of the last screen: art, logo, comment box and Subscribe (build_video's animations)."""
    if spec.get("background"):
        art = Image.open(ROOT / spec["background"]).convert("RGBA").resize((W, H), Image.LANCZOS)
    else:  # no art: the gameplay underneath shows through, dimmed so the text reads
        art = Image.new("RGBA", (W, H), (0, 0, 0, 110))
    logo = Image.open(ROOT / spec["logo"]).convert("RGBA")
    logo = logo.resize((720, round(720 * logo.height / logo.width)), Image.LANCZOS)
    art.alpha_composite(logo, ((W - logo.width) // 2, 40))
    card_box, sub_delay = (100, 1055, 970, 1305), 2.6
    click = bv.CLICK_SUB + sub_delay
    mask = Image.new("L", (card_box[2] - card_box[0], card_box[3] - card_box[1]), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, mask.width - 1, mask.height - 1), radius=36, fill=255)
    clear = Image.new("L", mask.size, 0)
    sx, sy = bv.SUB_AT
    for n in range(int(seconds * FPS) + 1):
        t = n / FPS
        img = art.copy()
        card = bv.social_frame("social_series", t, font, spec["keyword"]).crop(card_box)
        card.putalpha(Image.composite(card.getchannel("A"), clear, mask))
        img.alpha_composite(card, ((W - card.width) // 2, 440))
        layer = Image.new("RGBA", (bv.W, bv.H), (0, 0, 0, 0))
        bv.draw_subscribe(layer, t - sub_delay, font)
        img.alpha_composite(layer.crop((sx - 300, sy - 150, sx + 300, sy + 150)), (W // 2 - 300, 690))
        if t >= click - 0.7:
            xy = bv.cursor_at(t, [(click - 0.7, (1420, 990)), (click - 0.1, (1040, 850)),
                                  (click + 0.4, (1040, 850)), (click + 1.0, (1300, 960))])
            bv.draw_cursor(ImageDraw.Draw(img), *xy, 1.05 if 0 <= t - click < 0.12 else 1.25)
        img.save(folder / f"end{n:04d}.png", compress_level=1)
    events = [e for e in bv.splash_events("social_series", spec["keyword"]) if e[0] >= bv.TYPE_FROM]
    events += [(click, "click"), (click + 0.05, "pop")]
    track = np.zeros(int(bv.AR * (seconds + offset)))
    for at, name in events:
        i = int(bv.AR * (at + offset))
        clip = bv.sound(name)[:max(0, track.size - i)]
        track[i:i + clip.size] += clip
    with wave.open(str(folder / "end.wav"), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(bv.AR)
        w.writeframes((np.clip(track, -1, 1) * 32767).astype("<i2").tobytes())
    return folder / "end%04d.png", folder / "end.wav"


def card_png(image, lines, path, font):
    img = Image.open(ROOT / image).convert("RGBA").resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(img)
    y = 790
    for i, text in enumerate(lines):
        f = bv.load_font(64 if i == 0 else 42, font)
        x = 1240 - bv.text_w(d, text, f, 6) // 2
        d.text((x, y), text, font=f, fill=WHITE if i == 0 else CYAN, stroke_width=6, stroke_fill=BLACK)
        y += 90
    img.convert("RGB").save(path)


def main():
    ap = argparse.ArgumentParser(description="Assemble a devlog from cuts.json.")
    ap.add_argument("cuts")
    a = ap.parse_args()
    cuts_path = Path(a.cuts).resolve()
    ok, manifest, *_ = rights_gate.run(cuts_path.parent / "manifest.json", check_files=True)
    if not ok:
        return 1
    cuts = json.loads(cuts_path.read_text(encoding="utf-8"))
    for part in cuts["parts"]:
        low = rights_gate.hd_error(ROOT / part["file"])
        crop = [int(v) for v in part["crop"].split(":")] if part.get("crop") else [W, H]
        if low or min(crop[0], crop[1]) < rights_gate.MIN_HD_SHORT_SIDE:
            sys.exit(f"below HD: {part['file']} {low or part['crop']}")
    out = ROOT / "out" / f"{manifest['id']}.mp4"
    font = bv.find_font_path()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        total, spoken, names = 0.0, [], []
        for i, part in enumerate(cuts["parts"]):
            name = tmp / f"part{i}.mov"
            length = render_part(part, name)
            voice = part.get("voice")
            if voice == "own":
                spoken.append((total, total + length))
            elif voice:
                start = total + voice.get("delay", 0)
                spoken.append((start, start + bv.media_duration(ROOT / voice["file"]) - 1.0))
            total += length
            names.append(f"file '{name.as_posix()}'")
        (tmp / "list.txt").write_text("\n".join(names), encoding="utf-8")
        joined = tmp / "joined.mov"
        ff(["-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-c", "copy", str(joined)])

        overlays = []
        for i, (start, end, title, subtitle) in enumerate(cuts.get("labels", [])):
            png = tmp / f"label{i}.png"
            busy = any(a < end and b > start for a, b, _ in cuts.get("captions", []))
            label_png(title, subtitle, png, font, 130 if busy else 850)
            overlays.append((png, start, end))
        for i, (start, end, *lines) in enumerate(cuts.get("hooks", [])):
            png = tmp / f"hook{i}.png"
            hook_png(lines, png, font)
            overlays.append((png, start, end))
        for i, (start, end, image) in enumerate(cuts.get("images", [])):
            png = tmp / f"image{i}.png"
            card_png(image, [], png, font)
            overlays.append((png, start, end))
        for i, (start, end, text) in enumerate(cuts.get("captions", [])):
            png = tmp / f"cc{i}.png"
            caption_png(text, png, font)
            overlays.append((png, start, end - 0.01))
        topics = cuts.get("topic_list")
        if topics:
            times = [t for t, *_ in topics["items"]]
            for shown, (start, end) in enumerate(zip([topics["start"], *times], [*times, topics.get("end", total + 1)])):
                png = tmp / f"list{shown}.png"
                list_png(topics, shown, png, font)
                overlays.append((png, start, end - 0.01))
        card = cuts.get("end_card")
        if card:
            png = tmp / "card.png"
            card_png(card["image"], card["lines"], png, font)
            overlays.append((png, card["start"], total + 1))

        # Pack the overlays into a few tracks of non-overlapping pictures; each track is one input
        # (concat list with a transparent gap picture), so ffmpeg runs a handful of overlays, not hundreds.
        blank = tmp / "blank.png"
        Image.new("RGBA", (W, H), (0, 0, 0, 0)).save(blank)
        tracks = []
        for item in sorted(overlays, key=lambda o: o[1]):
            for track in tracks:
                if track[-1][2] <= item[1]:
                    track.append(item)
                    break
            else:
                tracks.append([item])
        overlays = []
        for k, track in enumerate(tracks):
            lines, pos = [], 0.0

            def hold(png, seconds):
                # 0.5 s chunks keep the next frame close, so ffmpeg never queues video waiting for it
                while seconds > 0.001:
                    step = min(0.5, seconds)
                    lines.extend([f"file '{png.as_posix()}'", f"duration {step:.3f}"])
                    seconds -= step

            for png, start, end in track:
                hold(blank, start - pos)
                hold(png, end - start)
                pos = end
            hold(blank, max(total - pos, 0.1) + 1)
            lines.append(f"file '{blank.as_posix()}'")
            lst = tmp / f"track{k}.txt"
            lst.write_text("\n".join(lines), encoding="utf-8")
            overlays.append((lst, 0, total + 1))

        args = ["-i", str(joined)]
        for lst, *_ in overlays:
            args += ["-f", "concat", "-safe", "0", "-i", str(lst)]
        music = cuts["music"]
        args += ["-stream_loop", "-1", "-i", music["file"]]
        graph, last = [], "0:v"
        for i, (_, start, end) in enumerate(overlays, 1):
            graph.append(f"[{i}:v]fps={FPS},format=rgba[o{i}];[{last}][o{i}]overlay=0:0:eof_action=pass[v{i}]")
            last = f"v{i}"
        # 0.8 s ramps: 1 inside a voice window, 0 outside it.
        duck = "+".join(f"clip((t-{s - 0.8:.2f})/0.8,0,1)*clip(({e + 0.8:.2f}-t)/0.8,0,1)" for s, e in spoken) or "0"
        gain = f"{music['alone']}-({music['alone']}-{music['under']})*min(1,{duck})"
        if music.get("from") is not None:  # quieter bed from this second on
            gain = f"({gain})*(1-(1-{music['factor']})*clip((t-{music['from']})/0.8,0,1))"
        graph.append(f"[{len(overlays) + 1}:a]loudnorm=I=-16,aresample=48000,atrim=0:{total},"
                     f"volume='{gain}':eval=frame,afade=t=out:st={total - 2:.2f}:d=2[m]")
        mix = "[0:a][m]"
        scene = cuts.get("end_scene")
        if scene:
            start = scene["start"]
            frames, sfx = end_scene(scene, total - start, tmp, font, start)
            n = len(overlays) + 2
            args += ["-framerate", str(FPS), "-i", str(frames), "-i", str(sfx)]
            graph.append(f"[{n}:v]setpts=PTS-STARTPTS+{start}/TB[end];"
                         f"[{last}][end]overlay=0:0:eof_action=repeat:enable='gte(t,{start})'[vend]")
            last = "vend"
            graph.append(f"[{n + 1}:a]aresample=48000,volume=0.5,"
                         f"apad,atrim=0:{total}[sfx]")
            mix += "[sfx]"
        graph.append(f"{mix}amix=inputs={mix.count('[')}:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
        out.parent.mkdir(exist_ok=True)
        ff(["-progress", str(ROOT / "out" / "render_progress.txt"), *args, "-filter_complex", ";".join(graph), "-map", f"[{last}]", "-map", "[a]", "-t", str(total),
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)])
    print(f"DEVLOG OK {out.relative_to(ROOT)}: {total:.1f} s, voice windows "
          + ", ".join(f"{s:.0f}-{e:.0f}" for s, e in spoken))
    return 0


if __name__ == "__main__":
    sys.exit(main())
