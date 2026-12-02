#!/usr/bin/env python3
"""Vertical 9:16 camera preview for an Unreal screen capture: follows the mouse, zooms into the Details panel.

  vertical_camera.py videos/<id>/cuts.json [--out out/check/<id>-vertical.mp4]

Reads the owner's segments (cuts.json): start/end in the take, speed, muted, holds, plus the voice retakes.
Camera: shots chosen by the owner in cuts.json {"camera": {"shots": [{"at": seconds in the final video,
"mode": "region"|"focus"|"track"|"panel", ...}]}}; each shot holds until the next one and glides 0.4 s.
"track" and "panel" follow the mouse (template match). Preview only: no banner, captions or end card.
Own footage only; the source is never modified.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
W, H, FPS = 1920, 1080, 30
OUT_W, OUT_H = 1080, 1920
TOP, BOTTOM = 46, 1076          # usable rows of the 1080p capture (black bar above, edge below)
EVERY = 3                       # find the cursor every Nth output frame
MIN_SCORE = 0.88


class Cursor:
    """Normalised cross-correlation of the white arrow over a whole frame (numpy FFT)."""

    def __init__(self, src, at=30.0, box=(1838, 466, 1866, 500)):
        frame = grab(src, at)
        x0, y0, x1, y1 = box
        ys, xs = np.where(frame[y0:y1, x0:x1] >= 235)
        if not len(xs):
            raise ValueError("cursor template not found in the reference frame")
        tx, ty = x0 + xs.min() - 3, y0 + ys.min() - 3
        t = frame[ty:ty + 28, tx:tx + 20].copy()
        self.th, self.tw = t.shape
        tz = t - t.mean()
        self.norm = np.sqrt((tz ** 2).sum())
        self.ft = np.fft.rfft2(tz, s=(H, W)).conj()

    @staticmethod
    def _box(a, h, w):
        c = np.cumsum(np.cumsum(np.pad(a, ((1, 0), (1, 0))), 0), 1)
        return c[h:, w:] - c[:-h, w:] - c[h:, :-w] + c[:-h, :-w]

    def find(self, gray):
        th, tw = self.th, self.tw
        cc = np.fft.irfft2(np.fft.rfft2(gray) * self.ft, s=(H, W))[:H - th + 1, :W - tw + 1]
        n = th * tw
        s, s2 = self._box(gray, th, tw), self._box(gray * gray, th, tw)
        ncc = cc / (np.sqrt(np.maximum(s2 - s * s / n, n * 150.0)) * self.norm)
        ncc[:TOP, :] = 0
        ncc[:, :40] = 0  # left panel has look-alike icons
        y, x = np.unravel_index(np.argmax(ncc), ncc.shape)
        return (float(x + 4), float(y + 4)) if ncc[y, x] >= MIN_SCORE else None


def grab(src, t):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", str(src), "-frames:v", "1", "-vf", "format=gray",
                          "-f", "rawvideo", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(H, W).astype(np.float32)


def read_frames(src, a, b, speed):
    vf = f"setpts=(PTS-STARTPTS)/{speed},fps={FPS}" if speed > 1 else f"fps={FPS}"
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", str(src), "-vf", vf,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    size = W * H * 3
    while True:
        buf = p.stdout.read(size)
        if len(buf) < size:
            break
        yield np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    p.wait()


def compose(frame, box, clip):
    """9:16 picture of box=(x0, y0, x1, y1) in source pixels. Only the part inside clip (no toolbars) is shown;
    everything else is a dark blurred backdrop."""
    im = Image.fromarray(frame)
    small = im.resize((108, 192), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3))
    out = ImageEnhance.Brightness(small.resize((OUT_W, OUT_H), Image.BILINEAR)).enhance(0.35)
    x0, y0, x1, y1 = box
    sx, sy = OUT_W / (x1 - x0), OUT_H / (y1 - y0)
    vx0, vy0, vx1, vy1 = max(x0, clip[0]), max(y0, clip[1]), min(x1, clip[2]), min(y1, clip[3])
    piece = im.resize((round((vx1 - vx0) * sx), round((vy1 - vy0) * sy)), Image.BICUBIC, box=(vx0, vy0, vx1, vy1))
    out.paste(piece, (round((vx0 - x0) * sx), round((vy0 - y0) * sy)))
    return out


def clamp_box(cx, cy, vw):
    """9:16 box of source width vw centred on (cx, cy), kept inside the capture when it can be."""
    vh = vw * 16 / 9
    x0 = min(max(cx - vw / 2, 0), W - vw) if vw <= W else (W - vw) / 2
    y0 = cy - vh / 2
    if vh <= BOTTOM - TOP:
        y0 = min(max(y0, TOP), BOTTOM - vh)
    return x0, y0, x0 + vw, y0 + vh


CANVAS = (360, 215, 1905, 1022)  # graph canvas and Details panel, without toolbars


def shot_view(shot, cur):
    """(box, clip) of one shot; a "clip" in the shot overrides the default."""
    box = shot_box(shot, cur)
    if "clip" in shot:
        return box, tuple(shot["clip"])
    if shot["mode"] == "region":
        return box, (shot["region"][0], CANVAS[1], shot["region"][2], CANVAS[3])
    if shot["mode"] == "box":
        return box, (box[0], CANVAS[1], box[2], CANVAS[3])
    return box, CANVAS


def shot_box(shot, cur):
    """Target box of one shot. Modes: region (fit its width, centred), focus (centre + view width),
    track (follow the mouse, with offset and optional "limit" box for the centre), panel (fixed x, follow the mouse up and down), box (exact source box,
    may start above the frame). Tracking shots take "dead" (px the mouse may move before the camera does) and
    "smooth" (0-1 follow speed per frame); every shot takes "blend" (seconds to glide in)."""
    mode = shot["mode"]
    if mode == "region":
        x0, y0, x1, y1 = shot["region"]
        vw = x1 - x0
        cy = (y0 + y1) / 2
        return (x0, cy - vw * 8 / 9, x1, cy + vw * 8 / 9)
    if mode == "box":
        return tuple(float(v) for v in shot["box"])
    if mode == "focus":
        return clamp_box(*shot["center"], shot["view"])
    if mode == "track":
        ox, oy = shot.get("offset", (0, 0))
        cx, cy = cur[0] + ox, cur[1] + oy
        if "limit" in shot:  # keep the camera centre inside [xmin, ymin, xmax, ymax]
            lx0, ly0, lx1, ly1 = shot["limit"]
            cx, cy = min(max(cx, lx0), lx1), min(max(cy, ly0), ly1)
        return clamp_box(cx, cy, shot["view"])
    if mode == "panel":
        return clamp_box(shot["x"], cur[1], shot["view"])
    raise ValueError(f"unknown shot mode {mode}")


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def render(cuts, out, silent):
    src = (ROOT / cuts["source"]).resolve(strict=True)
    if min(W, H) < 720:
        raise ValueError("source below 720p")
    holds = {int(k): v for k, v in cuts.get("holds", {}).items()}
    cursor = Cursor(src)
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OUT_W}x{OUT_H}",
                            "-r", str(FPS), "-i", "-", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
                            "-pix_fmt", "yuv420p", str(silent)], stdin=subprocess.PIPE)
    shots = sorted(cuts["camera"]["shots"], key=lambda x: x["at"])
    n_out, cur, ct = 0, [W / 2, H / 2], [W / 2, H / 2]
    prev_box = None
    box_now = None
    shot_i = -1
    for s in cuts["segments"]:
        first, last_img = True, None
        for fr in read_frames(src, s["start"], s["end"], s["speed"]):
            t = n_out / FPS
            while shot_i + 1 < len(shots) and shots[shot_i + 1]["at"] <= t:
                shot_i += 1
                prev_box, shot_t0 = box_now, t
            shot = shots[max(shot_i, 0)]
            if shot["mode"] in ("track", "panel"):
                if first or n_out % EVERY == 0:
                    found = cursor.find(fr.mean(axis=2).astype(np.float32))
                    if found and first:
                        cur, ct = list(found), list(found)
                    elif found:
                        dead = shot.get("dead", 40)
                        ct = [c + max(abs(g - c) - dead, 0) * (1 if g > c else -1) for c, g in zip(ct, found)]
                k = shot.get("smooth", 0.12)
                cur = [c + (g - c) * k for c, g in zip(cur, ct)]
            target = shot_view(shot, cur)
            if prev_box is None:
                box_now = target
            else:
                w = ease((t - shot_t0) / shot.get("blend", 0.5))
                box_now = tuple(tuple(p + (q - p) * w for p, q in zip(a, b)) for a, b in zip(prev_box, target))
            first = False
            last_img = compose(fr, *box_now)
            enc.stdin.write(last_img.tobytes())
            n_out += 1
        for _ in range(round(holds.get(s["n"], 0) * FPS)):
            enc.stdin.write(last_img.tobytes())
            n_out += 1
    enc.stdin.close()
    enc.wait()
    return n_out / FPS


def mux_audio(cuts, silent, out):
    src = (ROOT / cuts["source"]).resolve(strict=True)
    holds = {int(k): v for k, v in cuts.get("holds", {}).items()}
    parts, ins = [], []
    for i, s in enumerate(cuts["segments"]):
        a, b, k = s["start"], s["end"], s["speed"]
        n = (b - a) / k + holds.get(s["n"], 0)
        if s["muted"]:
            parts.append(f"anullsrc=r=48000:cl=stereo,atrim=0:{n},asetpts=PTS-STARTPTS[a{i}]")
        else:
            parts.append(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                         f"afade=t=in:d=0.03,afade=t=out:st={b - a - 0.03}:d=0.03"
                         + (f",apad=pad_dur={holds[s['n']]}" if holds.get(s["n"]) else "") + f"[a{i}]")
        ins.append(f"[a{i}]")
    parts.append("".join(ins) + f"concat=n={len(ins)}:v=0:a=1[ab]")
    mix, cmd = ["[ab]"], ["ffmpeg", "-v", "error", "-y", "-i", str(src)]
    retake = cuts.get("retake")
    if retake:
        files = []  # one input per distinct voice file; a clip may name its own "file"
        for c in retake["clips"]:
            f = str((ROOT / c.get("file", retake["file"])).resolve(strict=True))
            if f not in files:
                files.append(f)
                cmd += ["-i", f]
        for j, c in enumerate(retake["clips"]):
            s, e = c["retake_s"]
            idx = 1 + files.index(str((ROOT / c.get("file", retake["file"])).resolve(strict=True)))
            ms = int(c["at_final_s"] * 1000)
            parts.append(f"[{idx}:a]atrim={s}:{e},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=stereo,"
                         f"loudnorm=I=-28.4:TP=-3:LRA=7,afade=t=in:d=0.03,afade=t=out:st={e - s - 0.03}:d=0.03,"
                         f"adelay={ms}|{ms}[r{j}]")
            mix.append(f"[r{j}]")
    parts.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first[a]")
    wav = silent.with_suffix(".wav")
    subprocess.run(cmd + ["-filter_complex", ";".join(parts), "-map", "[a]", str(wav)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(silent), "-i", str(wav), "-c:v", "copy", "-c:a", "aac",
                    "-b:a", "192k", "-shortest", str(out)], check=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cuts", type=Path)
    ap.add_argument("--out", type=Path)
    args = ap.parse_args()
    try:
        cuts_path = args.cuts.resolve(strict=True)
        cuts = json.loads(cuts_path.read_text(encoding="utf-8"))
        out = args.out or ROOT / "out" / "check" / f"{cuts_path.parent.name}-vertical.mp4"
        out.parent.mkdir(parents=True, exist_ok=True)
        silent = out.with_name(out.stem + "-video.mp4")
        seconds = render(cuts, out, silent)
        mux_audio(cuts, silent, out)
        print(f"vertical preview {seconds:.1f} s -> {out}")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"error: {error}")


if __name__ == "__main__":
    main()
