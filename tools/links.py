#!/usr/bin/env python3
"""Print the owner's public links, one per line, ready to paste.

Usage: links.py [--all]   channel + subscribe, workshop, other channels; --all adds social profiles
"""
import argparse

CHANNEL = "https://www.youtube.com/@Carlo-Animator"
LINKS = [
    ("YouTube channel + subscribe", CHANNEL + "?sub_confirmation=1"),
    ("YouTube channel", CHANNEL),
    ("Workshop (Unreal for Animators)", "https://ianimate.net/workshops/unreal-for-animators"),
    ("iAnimate on YouTube", "https://www.youtube.com/@iAnimateWS"),
]
SOCIAL = [
    ("TikTok", "https://www.tiktok.com/@carloaninator"),
    ("Instagram", "https://www.instagram.com/carlo.animator/"),
    ("Threads", "https://www.threads.com/@carlo.animator"),
    ("Facebook", "https://www.facebook.com/profile.php?id=1476992758828392"),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--all", action="store_true", help="include social profiles")
    args = ap.parse_args()
    for name, url in LINKS + (SOCIAL if args.all else []):
        print(f"{name}: {url}")


if __name__ == "__main__":
    main()
