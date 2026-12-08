# Devlog: Nightfall District (UEFN Pro Bootcamp)

Game name: **Nightfall District** (final; cyberpunk, futuristic night look). Language: English. Playlist: `UEFN Pro Bootcamp`. Owner's weekly devlog of the game he builds in the bootcamp. Own footage only (screen captures of his project, rights `own`). Format follows `docs/script_format.md` (result first). Comment keyword: `UNREAL`. Every platform text asks to comment it and links the workshop.

## Project pitch (use in every episode, 1 line)
Minimalist 2.5D Metroidvania in UEFN: basic puzzles, combat rooms, movement skills to unlock, final boss and escape. Goal of the bootcamp: see how far the classic Metroidvania pieces can be pushed inside UEFN.

## Cadence and formats
- One or two devlogs per week (two only if the owner has time). Same title pattern: `Nightfall District Devlog #N: <one result>`; same banner and end card each week.
- **Main piece = full devlog video** (YouTube, 4-7 min, not a Short). It carries all the content. Beats follow the long format in `docs/script_format.md` (payoff first, visual change every 15 s, overlays over the moving viewport).
- **Companion Short** (<= 60 s, 9:16, YouTube Shorts, Reels, TikTok) per devlog: hook of what the episode shows, "Devlog #N of my UEFN Pro Bootcamp game", then points to the full video (`related_video`). It does not teach; the rest lives in the full video.

## Premiere and Discord showcase (owner, 8 Dec)
- The full devlog is a **YouTube Premiere** (scheduled, public at the set time), not a plain upload. The owner shares the Premiere link in the Pro Bootcamp Discord showcase channel, so the bootcamp watches live and sends traffic to the channel.
- Upload stays private/scheduled until the owner says "publica" and `tools/approval.py check <id>` passes. The YouTube API has no Premiere field: set "Premiere" for the scheduled video in YouTube Studio by hand (if Studio does not offer it for the API upload, upload that one video in Studio). Record the date, time and watch URL in the manifest.
- Date and time: pick a slot when most of the bootcamp is online (owner decides); the Discord post goes out with the watch URL and the thumbnail.
- The companion Short goes out after the Premiere starts, pointing to it (`related_video`).

## Devlog #1 (what exists today)
Real state: Room Manager that creates rooms; platforms; breakable platforms; killzones that send the player to the last checkpoint.

### Full video (about 5 min)
| Time | Screen | Voice / caption |
|---|---|---|
| 0:00-0:10 | Player falls into killzone, snaps to checkpoint, keeps running; banner `NIGHTFALL DISTRICT #1` | "Die, respawn at the last checkpoint, keep going. Here is how it works." (say "UEFN") |
| 0:10-0:30 | Montage: rooms, breakable platform, boss silhouette/concept if any | "This is week 1 of a Metroidvania I build for the UEFN Pro Bootcamp. By the end you'll see how rooms get built from one manager." (open loop) |
| 0:30-1:15 | Pitch card + gameplay | The idea: 2.5D, puzzles with basic mechanics, combat rooms, movement skills to unlock, final boss and escape. Bootcamp goal: how far UEFN can go with the classic Metroidvania pieces. |
| 1:15-2:30 | Room Manager in editor: create a room live | How rooms are created, config, why one manager instead of hand-placing. |
| 2:30-3:20 | Static vs breakable platforms | How a platform breaks, trigger, reset. |
| 3:20-4:20 | Killzone and checkpoint logic (zoom one node, back to gameplay) | Killzone sends you to the last checkpoint, not the start; how the checkpoint is stored. |
| 4:20-5:00 | Roadmap card: Rooms > Puzzles > Combat > Movement skills > Boss > Exit | Next devlog: you get your first skill, the slide. "Comment UNREAL and tell me: slide or double jump first?" |

### Companion Short (about 25 s, micro-tip style)
| Time | Screen | Voice / caption |
|---|---|---|
| 0:00-0:03 | Killzone fall, checkpoint respawn; hook text `DEVLOG #1` | "I'm building a Metroidvania in UEFN." |
| 0:03-0:08 | Breakable platform, room creation clip | "Week 1: rooms from one manager, platforms that break, killzones with checkpoints." |
| 0:08-0:22 | 2-3 fast cuts of gameplay | "Devlog 1 of my UEFN Pro Bootcamp game." |
| 0:22-0:27 | Arrow to the full video | "Full devlog on the channel. Comment UNREAL: slide or double jump first?" |

## Recording list (owner)
1. Gameplay: fall into killzone, respawn at checkpoint (2 takes, different rooms).
2. Breakable platform break, close up.
3. Room Manager: create a room live in the editor (screen record, 1080p+, nothing below 720p); longer take for the full video.
4. Verse/device logic of killzone and checkpoint (zoom on one node, then back to gameplay).
5. Owner voiceover (Spanish speech-to-text is fine; captions in the video language he picks).

## Discord project description (draft, English)
For the official Pro Bootcamp Discord "project description" field; goal is to send bootcamp and UEFN people to the channel.

> **Nightfall District** (cyberpunk night Metroidvania): a minimalist 2.5D Metroidvania built in UEFN for the Pro Bootcamp. Basic puzzles, combat rooms, movement skills to unlock, a final boss and an escape. Goal: see how far the classic Metroidvania pieces can be pushed inside UEFN. Weekly devlogs show the Room Manager, breakable platforms, killzones and checkpoints, and what comes next: https://www.youtube.com/@Carlo-Animator (playlist: UEFN Pro Bootcamp). Tell me which skill to add first!

Owner posts it; the playlist link goes in once the playlist exists (created private, public on "publica").

## First room design (owner, 4 Dec)
1. Start: the player jumps across platforms; some collapse.
2. More collapsing platforms.
3. The player reaches the **slide** pickup (first skill; double jump is the fallback if slide changes).
4. After it: collapsing platforms again, plus a block that can only be passed by sliding, which teaches the skill.

Devlog #1 shows no skill yet. Its open loop and end card tease the next devlog: "next week you get the slide". Devlog #2 shows the slide pickup and the block.

## Roadmap shown on the end card
Rooms > Puzzles > Combat rooms > Movement skills > Boss > Exit.
