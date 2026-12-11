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

## Devlog #2 (draft, 9 Dec 2026)
Result shown: the player picks up the **slide**, then slides under the block that nothing else passes. Hook of the episode: "You just got your first skill." Real state to confirm with the owner: slide pickup, slide movement, the sliding block, collapsing platforms around them (first room design above). If slide changed, double jump is the fallback; adjust the title.

Title: `Nightfall District Devlog #2: Your First Skill, the Slide` (no hashtags). Playlist `UEFN Pro Bootcamp`. Premiere as in #1.

### Full video (about 5 min)
| Time | Screen | Voice / caption |
|---|---|---|
| 0:00-0:10 | Player grabs the pickup, slides under the block that blocked the way; banner `NIGHTFALL DISTRICT #2` | "One pickup, and a wall that was impossible is now a shortcut. Here is how the slide works in UEFN." |
| 0:10-0:30 | Montage: slide, collapsing platforms, the block | "Week 2 of my UEFN Pro Bootcamp Metroidvania. By the end you'll see how the game teaches a skill without a single tutorial text." (open loop) |
| 0:30-1:00 | Recap of #1 (rooms, checkpoint) and roadmap card at Movement skills | One line of pitch, one line of where we are. |
| 1:00-2:15 | Slide pickup: device or Verse that grants the skill | How the skill is granted and stored, why it persists after respawn at a checkpoint. |
| 2:15-3:30 | The slide itself in editor | How the slide starts, its duration, the lowered hitbox, speed, and exit. |
| 3:30-4:20 | The block only the slide passes | How the block is sized so slide is the only answer; first room teaches it by design (collapsing platforms before and after). |
| 4:20-5:00 | Roadmap card: Rooms > Puzzles > Combat > Movement skills > Boss > Exit | Next devlog: teaser (owner picks). "Comment UNREAL and tell me: what skill should come after the slide?" |

### Companion Short (about 25 s)
| Time | Screen | Voice / caption |
|---|---|---|
| 0:00-0:03 | Slide under the block; hook text `FIRST SKILL` | "I just gave my UEFN Metroidvania its first skill." |
| 0:03-0:08 | Pickup, then the block that only the slide passes | "Week 2: the slide, and a block that teaches it with no tutorial." |
| 0:08-0:22 | 2-3 fast cuts of sliding in the room | "Devlog 2 of my UEFN Pro Bootcamp game." |
| 0:22-0:27 | Arrow to the full video | "Full devlog on the channel. Comment UNREAL: which skill next?" |

### Recording list (owner)
1. Slide pickup and first slide (2 takes).
2. Slide through the block, close up, plus a failed try without the skill.
3. Collapsing platforms before and after the block, one clean run of the whole first room.
4. Editor: pickup device or Verse, slide logic, block setup (zoom one node, then back to gameplay). 1080p+, nothing below 720p, no lobby UI.
5. Voiceover.

## Devlog #2 (real recording, 11 Dec 2026; replaces the draft above)
Source: `docs/analysis/devlog02_transcript.md`. The real episode is bigger than "the slide": **Save Room system** (checkpoint plus saved state in Verse), the **ability pickup** (crystal, trigger, ability granter, ability component), a **melee tutorial mission** (punch, push, combo, doors), and a gameplay run with collapsing platforms (checkpoint, -10 HP), the slide and the block. The outro (next week: enemies; subscribe; comment `UNREAL`) is already baked into the recording.

Title (proposal, owner confirms): `Nightfall District Devlog #2: Save Room, First Skill and Melee Tutorial in UEFN`. Short title option: `Devlog #2: I Built a Save Room in UEFN`. No hashtags. Playlist `UEFN Pro Bootcamp`. Premiere as in #1.

### Full video edit (about 5 min; recording `UEFN_Video_withOutro.mp4` is 4:43, owner's voice)
Rule: result first (`docs/script_format.md`). The recording starts straight in the editor, so the intro is built from Playthroughs clips plus the two intro voiceovers.
| Time | Screen | Voice | Source |
|---|---|---|---|
| 0:00-0:12 | Playthroughs: save at the machine, fall, respawn, slide under the block (banner `NIGHTFALL DISTRICT #2`) | `Intro_Devlog_02_part1.wav`: "This is the week two of the Metroidvania that I'm building in UEFN Pro Bootcamp." | Playthroughs + wav1 |
| 0:12-0:35 | Montage: save room, crystal pickup, dummy punch, doors | `Intro_Devlog_02_part2.wav` (promise: camera style, checkpoint plus save room, quest system for the melee tutorial) | Playthroughs + wav2 |
| 0:35-2:22 | Level overview, save room prefab, save device, Verse, Canvas-made machine | owner's voice, video 00:00-01:47 | video |
| 2:22-3:05 | Crystal pickup in editor: trigger, ability granter, ability component, Verse | video 01:48-02:30 | video |
| 3:05-4:00 | Slide/dash challenge and melee dummy room fly-through | video 02:31-03:25 | video |
| 4:00-4:25 | Gameplay: save, collapsing platforms (checkpoint, -10 HP) | video 03:26-03:50 | video |
| 4:25-4:50 | Gameplay: slide pickup, slide under the block | video 03:50-04:06 | video |
| 4:50-5:10 | Gameplay: melee mission, punch, push, combo, doors open | video 04:07-04:25 | video |
| 5:10-5:27 | Outro: next week enemies, "comment UNREAL" | video 04:26-04:43 (already recorded) | video |
Notes: the owner says the tutorial for slide and dash is not made yet; do not promise it. The four editor segments are long: break them with a gameplay cut at least every 15 s (reuse the Playthroughs clips) and zoom on one node. The intro promises a quest system; the recording only shows the mission/tutorial, so word the promise as "the mission system for my melee tutorial".

### Companion Short (about 25 s)
| Time | Screen | Voice / caption |
|---|---|---|
| 0:00-0:03 | Slide under the block, then door opens; hook text `SAVE ROOM` | "My UEFN Metroidvania now remembers your progress." |
| 0:03-0:09 | Save machine, fall, respawn at the checkpoint | "Week 2: a save room, a first skill, and a melee tutorial." |
| 0:09-0:22 | Crystal pickup, slide, dummy punches, doors | "Devlog 2 of my UEFN Pro Bootcamp game." |
| 0:22-0:27 | Arrow to the full video | "Full devlog on the channel. Comment UNREAL: what should the first enemy be?" |
Voice for the Short: record a new line or reuse intro part1 (the video voice is explanatory, not hook-style).

### Open for the owner
1. Playthroughs clips are not in Drive yet (only the mp4 and two wavs).
2. Confirm the title above, and the final fix for the intro wording.
3. Camera style is promised in intro part2 but not shown in the recording: add a Playthroughs clip that shows the 2.5D camera, or trim the promise.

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

## Production recipe (from devlog #1, 8 Dec 2026)
Owner talks in their own words: give talking points, not a script. Takes go in `data/clips/Devlog_BootCamp/Devlog_0N/`, new versions with `_v2`.

| Take | Content | Edit |
|---|---|---|
| `MontageIntro` (silent gameplay) | falls and respawns | 1.4x, hook words synced to each event |
| `Intro_voice-Over` (audio) | 15-20 s, what the episode shows | over `MontageRoom`, banner first 3.5 s, music lower from here |
| `UEFN_Logic` (screen and voice) | editor explanation, ends with the gameplay result | labels on top, burned captions |
| `Outro_V2_part1` / `part2` (audio) | next topics / comment and subscribe | blurred montage with topic list / end screen |

Steps: transcribe (faster-whisper), clean the voice files, copy `videos/nightfall-devlog-01*/cuts.json` and edit times, `compose_devlog.py`, `compose_devlog_short.py` (also `--splash social_full`), manifests and `spec.json`, approval sheet, upload and schedule.

