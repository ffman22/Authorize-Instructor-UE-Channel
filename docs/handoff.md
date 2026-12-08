# Handoff

## Checkpoint
Checkpoint (30 Nov 2026, afternoon; overwrite at every recap):
- Facebook Page catch-up approved and scheduled (1-3 Dec: 3 Reels, 2 YouTube link posts); table and ids in `docs/facebook_catchup.md`. Necromunda Reel and link post approved and scheduled 4 Dec.
- AC fixes live: YouTube texts, tags, Related video; Instagram and TikTok captions with the three AC hashtags.
- AC full reel, YouTube Studio on 30 Nov: thumbnail click-through 20%, average view 0:19 of 1:58, about 13 views.
- YouTube API token renewed 30 Nov 15:15 (channel Carlo Animator confirmed) after fixing `--auth`. If it expires again in 7 days, check whether the Google OAuth app is in "Testing" status (not checked).
- Necromunda Short is live on TikTok since 30 Nov 22:04 Paris (shown in TikTok Studio); YouTube `5LVCkL862zw` not re-checked.
- Necromunda Short published 1 Dec 00:38 Paris (Metricool): Instagram `DgYmmoFtDAB` (ffman22 invite), Threads `DgYmmZjiV7s`, Facebook Reel `1191769790188105`; Warhammer hashtags, full reel announced for 2 Dec. Facebook link post 4 Dec 18:00 (id 448606767). Not opened on the platforms yet.
- Promo-04 replaced (owner approved): Metricool id 448071657, TikTok 1 Dec 22:00 Paris, public, "your brand" on, pending; old native post deleted. Check it went live. Metricool preview shows the TikTok caption overlapping the lower block: check on the live post; promos 01-03 renders lack the lower block and badge.
- 2 Dec 2026: episode 1 `ue5-secret-01-state-aliases` rendered (`out/ue5-secret-01-state-aliases.mp4`, 53.2 s with splash), cover `out/thumbs/ue5-secret-01-state-aliases-brand.jpg`, texts in the manifest, approval sheet `out/review/approval-sheet.html`. Approved by the owner 2 Dec; YouTube `hdV5bEUChys` private, publishAt 3 Dec 17:00 UTC; TikTok (Metricool 450348708, no AI label by owner's order) and Facebook Reel (450348729) pending 3 Dec 18:00 Paris, both with the social_series splash render (Drive 1AXJQ3jtBcIVMuTxzqdvAMCMfkEGJL5tI). Check they went live and the YouTube first comment (403, by hand). Black Flag clips for the credibility part still missing.
- Lessons from episode 1 are in `docs/decisions.md` (2 Dec entries). Next episodes (conduits, cached pose): ask the owner to record concrete steps first (`memory: scripts too generic`), then reuse `cuts.json` + `vertical_camera.py` + `compose_short.py` + `series_thumb.py`. Open: Black Flag clips, YouTube first comment by hand, check the 3 Dec posts went live, `data/social_stats.json` is updated by the tracker and left out of the commit.
- Uncommitted: only `data/social_stats.json` (tracker output).

Previous checkpoint, still open items:
- AC reel announcement (29 Nov 23:04 Paris): public on Instagram `DgV3JImNPiA` (ffman22 invite), Threads `DgV3I45IlNf`, TikTok `7713717991120129313`; links in `videos/reel-ac-announce/post.json`. Compare reach with the new cover. AC full `246Bwxt6YpQ` is public since 29 Nov 22:00 Paris, GAMEANIMATION comment CTA still missing from its description.
- AC Short `VLqWpu-oKA4`: permission, approved, private, moved to 27 Nov 21:00 UTC (22:00 Paris). After public: pin GAMEANIMATION comment by hand (403); compare results (the 18:00 slot test no longer applies).
- AC social cut live on TikTok since 27 Nov 22:00 Paris; old 28 Nov post gone. Instagram Reel `DgQpUEFBs-t` and Threads posted 27 Nov (collaborator invites: ffman22, serberox). TikTok still has posts scheduled 29 Nov (promo), 30 (Necromunda Short) and 1 Dec (promo); promo texts unapproved.
- Scheduled without approval record (private, 21:00 UTC): AC full `246Bwxt6YpQ` 29 Nov, Necromunda Short `5LVCkL862zw` 30, Necromunda full `R_N6gR8UifE` 2 Dec; no comment CTA yet.
- TikTok re-upload (28 Nov): done. Two 0-view posts deleted (restorable 30 days); scheduled in Metricool (brand 8424937, auto publish, public): curves 2 Dec (id 445822386), promo-01 3 Dec (id 445830040, brand line in caption, TikTok "your brand" disclosure on), 22:00 Paris. Check after each date that it went live. Copy to Drive `2-shorts-rendered` still pending.
- Paused: promo-02/03/04 (private, undated). Owner reviews texts, dates, spec.json; then apply live metadata, move Necromunda full to 3 Dec (no update tool). promo-01 stays.
- Live SD upscales: curves `f-_v3SD4Kv8` (re-cut under 60 s from HD), Lyra `a-LFa0dxDCM` (needs 1080p export); Instagram/TikTok copies unchecked.
- Gemini: hook fires; `gemini_review.py` works; images need billing (free quota 0). Result-first drafts (trailer, social vertical, series 1-3): credits and 7 series confirmed; owner reviews tone, then records.
- Editor pilot (28 Nov): own pipeline on the curves tutorial (local Whisper, owner-approved pause cuts) imported into DaVinci 18.6.2 as FCP7 XML: 10 clips, 4:36 (`out/timelines/`); owner approved: works well, very good cuts. Saved as `tools/cut_timeline.py` (rebuild gives the same clips). herk-edit-kit not approved. Whisper notes: `docs/decisions.md`.
- Stats review (28 Nov) saved in `docs/stats_review_2026-11-28.md`: proposals await owner decision; Instagram Reels public data added; retention still missing (Metricool brand 8424937 linked but empty until history syncs; vidIQ linked to @carlo.animator by username only).
- Social tracker artifact (29 Nov): all 10 sources are live Metricool queries, data window 1 Nov 2026 to 31 Dec 2027; adds scheduled posts and short-video retention. Owner opened it 29 Nov: 0 sources failed. Metricool sends no YouTube per-video views yet and no public/private status. TikTok post of 25 Nov links the hidden SD copy `Dn_iRxQiN2M`.
- Reference Short analysis (J0UkQu53Lso, format lessons only) in `docs/analysis/`.
- Kit 0.5.1 recorded (agents-office 0.2.1 fix): on the PC start a new session so install-mods pulls the plugin, then retry `/agentes-office`.
- Open: yt-dlp vs never-rip rule; Drive for Desktop missing, media not synced.
- Older: YouTube API audit (`q-yt-audit`); Instagram highlights; ffman22 collaborator invites; plan in `docs/instagram_plan.md`.
- 8 Dec 2026: devlog 1 rendered (`out/nightfall-devlog-01.mp4`, 4:04, outro parts 1 and 2 in) from `videos/nightfall-devlog-01/`; waiting for the owner's review. Nothing uploaded; no companion Short yet.
- 8 Dec 2026: devlog 1 ready for approval (`out/review/approval-sheet.html`): long 9 Dec 17:00 UTC, Short 10 Dec 17:00 UTC (`nightfall-devlog-01-short`, social copy `out/nightfall-devlog-01-short-social.mp4`). Nothing uploaded or scheduled; playlist `UEFN Pro Bootcamp` and YouTube end screen still to do.
- 8 Dec 2026: devlog Short scheduled in Metricool for 9 Dec 19:00 Paris (Instagram 458702827, Facebook 458702877, TikTok 458702980), without the vertical cover yet. YouTube upload (long and Short) waits for the owner to finish the Google sign-in. Threads is not connected in Metricool.
