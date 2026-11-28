#!/usr/bin/env python3
"""Rough cut for DaVinci Resolve: transcribe a video, propose pause cuts, export a timeline.

  propose VIDEO  writes out/transcripts/<name>/words.json and out/timelines/<name>.cuts.json
  build VIDEO    turns the owner-approved cuts file into out/timelines/<name>.xml (FCP7 XML)

Own or permitted footage only. The source video is never modified.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL = "large-v3-turbo"


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, check=True)


def probe(video):
    data = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(video)).stdout)
    v = next(s for s in data["streams"] if s["codec_type"] == "video")
    a = next((s for s in data["streams"] if s["codec_type"] == "audio"), None)
    if a is None:
        raise ValueError("the video has no audio stream")
    fps = Fraction(v["r_frame_rate"])
    seconds = float(data["format"]["duration"])
    frames = int(v.get("nb_frames") or round(seconds * fps))
    return {"fps": fps, "frames": frames, "width": v["width"], "height": v["height"],
            "channels": int(a["channels"]), "seconds": seconds}


def add_cuda_dlls():
    """Windows: make the pip-installed CUDA libraries loadable."""
    if os.name != "nt":
        return
    for folder in (Path(sys.prefix) / "Lib" / "site-packages" / "nvidia").glob("*/bin"):
        os.add_dll_directory(str(folder))
        os.environ["PATH"] = str(folder) + os.pathsep + os.environ["PATH"]


def transcribe(video, language, prompt, device):
    add_cuda_dlls()
    import numpy as np
    from faster_whisper import WhisperModel

    # PCM through ffmpeg: PyAV 19 breaks faster-whisper's own file input
    raw = run("ffmpeg", "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "-").stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    model = WhisperModel(MODEL, device=device, compute_type="float16" if device == "cuda" else "int8")
    segments, _ = model.transcribe(audio, language=language, word_timestamps=True,
                                   condition_on_previous_text=False, initial_prompt=prompt)
    return [{"start": s.start, "end": s.end, "text": s.text.strip(),
             "words": [[w.start, w.end, w.word.strip()] for w in s.words]} for s in segments]


def silences(video, noise_db):
    log = run("ffmpeg", "-hide_banner", "-nostats", "-i", str(video), "-vn", "-af",
              f"silencedetect=noise={noise_db}dB:d=0.3", "-f", "null", "-").stderr.decode("utf-8", "replace")
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    spans = []
    for start, end in zip(starts, ends):
        if spans and start - spans[-1][1] < 0.05:
            spans[-1][1] = end
        else:
            spans.append([max(start, 0.0), end])
    return spans


def propose_cuts(spans, words, min_pause, pad):
    cuts = []
    for start, end in spans:
        if end - start < min_pause:
            continue
        # no padding at the very start of the file: there is no speech before it
        a, b = (0.0 if start < 0.05 else start + pad), end - pad
        if b - a <= 0.1:
            continue
        before = " ".join([w[2] for w in words if w[1] <= a + 0.3][-6:])
        after = " ".join([w[2] for w in words if w[0] >= b - 0.3][:6])
        cuts.append({"start": round(a, 2), "end": round(b, 2), "note": f"pause | {before} || {after}"})
    return cuts


def kept_ranges(cuts, fps, total):
    keep, pos = [], 0
    for cut in sorted(cuts, key=lambda c: c["start"]):
        a, b = round(cut["start"] * fps), min(round(cut["end"] * fps), total)
        if a < 0 or b <= a:
            raise ValueError(f"bad cut: {cut['start']}-{cut['end']}")
        if a > pos:
            keep.append((pos, a))
        pos = max(pos, b)
    if pos < total:
        keep.append((pos, total))
    if not keep:
        raise ValueError("the cuts remove the whole video")
    return keep


def el(parent, tag, text=None, **attrs):
    node = ET.SubElement(parent, tag, attrs)
    if text is not None:
        node.text = str(text)
    return node


def timeline_xml(video, info, keep, name):
    base = round(info["fps"])
    ntsc = "FALSE" if info["fps"] == base else "TRUE"
    length = sum(o - i for i, o in keep)

    def rate(parent):
        node = el(parent, "rate")
        el(node, "timebase", base)
        el(node, "ntsc", ntsc)

    def timecode(parent):
        node = el(parent, "timecode")
        rate(node)
        el(node, "string", "00:00:00:00")
        el(node, "frame", 0)
        el(node, "displayformat", "NDF")

    root = ET.Element("xmeml", version="5")
    seq = el(root, "sequence", id="seq1")
    el(seq, "name", name)
    el(seq, "duration", length)
    rate(seq)
    timecode(seq)
    media = el(seq, "media")
    video_node = el(media, "video")
    chars = el(el(video_node, "format"), "samplecharacteristics")
    rate(chars)
    el(chars, "width", info["width"])
    el(chars, "height", info["height"])
    el(chars, "pixelaspectratio", "square")
    audio_node = el(media, "audio")
    channels = min(info["channels"], 2)
    tracks = [el(video_node, "track")] + [el(audio_node, "track") for _ in range(channels)]

    pos, described = 0, False
    for n, (i, o) in enumerate(keep, 1):
        ids = [f"v{n}"] + [f"a{n}-{c}" for c in range(1, channels + 1)]
        for k, (track, clip_id) in enumerate(zip(tracks, ids)):
            clip = el(track, "clipitem", id=clip_id)
            el(clip, "name", video.name)
            el(clip, "duration", info["frames"])
            rate(clip)
            for tag, value in (("start", pos), ("end", pos + o - i), ("in", i), ("out", o)):
                el(clip, tag, value)
            file_node = el(clip, "file", id="file1")
            if not described:
                el(file_node, "name", video.name)
                el(file_node, "pathurl", "file://localhost/" + video.as_posix().lstrip("/").replace(" ", "%20"))
                rate(file_node)
                el(file_node, "duration", info["frames"])
                timecode(file_node)
                file_media = el(file_node, "media")
                size = el(el(file_media, "video"), "samplecharacteristics")
                el(size, "width", info["width"])
                el(size, "height", info["height"])
                el(el(file_media, "audio"), "channelcount", info["channels"])
                described = True
            if k:
                source = el(clip, "sourcetrack")
                el(source, "mediatype", "audio")
                el(source, "trackindex", k)
            for j, other in enumerate(ids):
                link = el(clip, "link")
                el(link, "linkclipref", other)
                el(link, "mediatype", "video" if j == 0 else "audio")
                el(link, "trackindex", max(j, 1))
                el(link, "clipindex", n)
        pos += o - i

    ET.indent(root)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE xmeml>\n'
            + ET.tostring(root, encoding="unicode")), length


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("propose", help="transcribe and list pause cuts for the owner to approve")
    p.add_argument("video", type=Path)
    p.add_argument("--language", default="en")
    p.add_argument("--prompt", default="Um, uh, so... an Unreal Engine tutorial.", help="terms to help the transcript")
    p.add_argument("--device", choices=("cuda", "cpu"), default="cuda")
    p.add_argument("--min-pause", type=float, default=0.9, help="shortest silence to cut, seconds")
    p.add_argument("--pad", type=float, default=0.2, help="silence kept on each side, seconds")
    p.add_argument("--noise-db", type=float, default=-38)
    p.add_argument("--force", action="store_true", help="overwrite an existing cuts file")
    b = sub.add_parser("build", help="export the timeline from an approved cuts file")
    b.add_argument("video", type=Path)
    b.add_argument("--cuts", type=Path, help="default: out/timelines/<name>.cuts.json")
    b.add_argument("--out", type=Path, help="default: out/timelines/<name>.xml")
    args = parser.parse_args()

    try:
        video = args.video.resolve(strict=True)
        info = probe(video)
        timelines = ROOT / "out" / "timelines"
        default_cuts = timelines / f"{video.stem}.cuts.json"
        if args.command == "propose":
            if default_cuts.exists() and not args.force:
                raise ValueError(f"{default_cuts} exists (it may hold approved edits); use --force")
            if min(info["width"], info["height"]) < 720:
                raise ValueError(f"source is {info['width']}x{info['height']}, below 720p")
            segments = transcribe(video, args.language, args.prompt, args.device)
            folder = ROOT / "out" / "transcripts" / video.stem
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "words.json").write_text(json.dumps(segments), encoding="utf-8")
            (folder / "transcript.txt").write_text(
                "\n".join(f"{s['start']:.2f}-{s['end']:.2f} {s['text']}" for s in segments), encoding="utf-8")
            words = [w for s in segments for w in s["words"]]
            cuts = propose_cuts(silences(video, args.noise_db), words, args.min_pause, args.pad)
            timelines.mkdir(parents=True, exist_ok=True)
            default_cuts.write_text(json.dumps(cuts, indent=1), encoding="utf-8")
            removed = sum(c["end"] - c["start"] for c in cuts)
            print(f"{len(cuts)} cuts, {removed:.1f} s of {info['seconds']:.1f} s -> {default_cuts}")
        else:
            cuts = json.loads((args.cuts or default_cuts).read_text(encoding="utf-8"))
            keep = kept_ranges(cuts, info["fps"], info["frames"])
            out = args.out or timelines / f"{video.stem}.xml"
            text, length = timeline_xml(video, info, keep, out.stem)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(text, encoding="utf-8")
            print(f"{len(keep)} clips, {float(length / info['fps']):.2f} s -> {out}")
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        detail = getattr(error, "stderr", None)
        sys.exit(f"error: {error}" + (f"\n{detail.decode('utf-8', 'replace')[-600:]}" if detail else ""))


if __name__ == "__main__":
    main()
