# Unreal Shorts studio — notes for Claude sessions

Read this first; open only the file the task needs (map in `README.md`). Budgets: `docs/context_budget.md`.

## Intent
- Professional animator channel (Unreal tutorials, reels, industry commentary). Long videos and Shorts in equal numbers; Shorts keep the channel active. Shorts = one tip each, cut by Claude from the owner's own long videos (own footage only).
- Playlists by Unreal topic (e.g. Lighting, Materials, Niagara, Sequencer). Uploads stay private/scheduled until the owner says "publica".
- Older personal-channel videos are re-uploaded here by the same pipeline.

## Pipeline (one manifest per Short: `videos/<id>/manifest.json`)
0. Social media research rules apply: `docs/research_rules.md` (spec, 4 approval gates); every script follows `docs/script_format.md` (result first).
1. Owner drops the source video in `data/clips/` and names the tip.
2. Claude cuts the Short (≤ 60 s, 9:16) and fills the manifest (rights `own`, source, timestamps).
3. `tools/rights_gate.py` must pass, then `tools/build_video.py` renders `out/<id>.mp4`.
4. After the owner approves, `tools/youtube_upload.py` uploads private/scheduled; `tools/instagram_publish.py` if set up.
5. Slots from `tools/best_times.py` (vidIQ or YouTube Data API) into `docs/posting_strategy.md`.

## Rules (verifiable)
- Language: chat in Spanish; files, code, commits in English. Check: commit message and file names are English.
- Rights: only `own` footage or licensed/permission clips with proof (owner's work under NDA: his attestation, `docs/rights_and_policy.md`). Never scrape or rip platform videos. Check: `python3 tools/rights_gate.py videos/<id>/manifest.json` exits 0 before render and upload.
- Owner approval first: no upload, schedule, thumbnail or live metadata change before the owner has seen name, source, images, texts and date (`tools/approval.py sheet`) and approved. Check: `python3 tools/approval.py check <id>` exits 0.
- Comment keyword: `UNREALZERO` only on iAnimate workshop ads; `UNREAL` on Unreal channel and series videos, `GAMEANIMATION` on non-Unreal footage (AC Shadows).
- Comment CTA: every platform text (description, captions, first comment, Threads, community) asks to comment the video's keyword. Check: the approval sheet shows it in each.
- Reuse first: before making any card, cover, logo, overlay, splash or render, look in [asset_catalog.md](docs/asset_catalog.md); use what exists as is and add a row for anything new. Check: the reply names the asset reused or says none is listed.
- Public video `CYHdjr9YwV0` is already fixed by the owner: do not touch it.
- Assets (video, images, audio, PSD, exports) live on Google Drive, never in git; git keeps code and text. Check: `git ls-files` lists no media file.
- Renders: `out/` is staging until the owner approves; then move the file to Drive `2-shorts-rendered` (`G:\My Drive\Unreal Shorts Studio`), point `video_file` there, delete the local copy. Check: `rights_gate.py` exits 0 and the approved file is not in `out/`.
- Analysis of YouTube, Instagram and TikTok videos is done in Gemini through Drive `8-gemini-analysis` (`docs/drive_catalog.md`); only text results enter the repo.
- HD only, never SD: nothing below 720p is uploaded to any platform (manual TikTok too); an upscaled render of a low-res source does not count. Check: `rights_gate.py` exits 0 with the source in `data/clips/`.
- Upload default is private/scheduled, never public-now, until the owner says "publica". Check: `privacy` is `private` or `publish_at` is set.
- Never commit tokens, `client_secret.json`, `token.json` or `.env`. Check: `git status` shows none.
- Gemini first: video analysis, transcripts, long summaries and drafts go to `tools/gemini_task.py` / `find_moments.py`, not Claude. Check: `gemini_task.py --usage` grows on days with that work.
- Model routing: Sonnet does the daily loop; hard code and API debugging go to `opus-engineer`; mechanical checks to `haiku-checker`; strategy to `opus-strategist` ([model_routing.md](docs/model_routing.md)).
- Workshop link: every Short and Unreal video links the workshop (`https://ianimate.net/workshops/unreal-for-animators`) in its description, or sets `cta` for a burned-in end card. Check: `rights_gate.py` exits 0.
- Short chat replies: 3–5 lines; answer first.
- Record every change in the same commit: new files in `README.md` map, decisions in `docs/decisions.md`, checkpoint in `docs/handoff.md`.
- After editing any `CLAUDE.md`, rule or skill: `python3 tools/context_budget.py --strict`. Check: exit code 0.

## Gotchas
- Schedules in docs go stale: check the live YouTube status before warning about or changing a publish date.
- Project kit: docs stay flat in `docs/`. Recap with `/clear` (`.claude/kit.json`), not `kit-recap`/`kit-audit` (they expect `docs/pipeline/`). `kit.py update` re-seeds duplicates: remove them (`docs/decisions.md`).
- Cloud Python: use a virtual environment (`./install.sh` creates it).
- ffmpeg must exist (`ffmpeg -version`).
- The owner dictates in Spanish with speech-to-text errors: read for intent.
