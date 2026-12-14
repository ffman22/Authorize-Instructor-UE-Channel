# Handoff

## Checkpoint
Checkpoint (14 Dec 2026; overwrite at every recap):
- Devlog 1 (9 Dec) live. Devlog 2 live 13 Dec: long `umiuaSD9CyI` (Premiere 18:00 Paris, playlist `UEFN Pro Bootcamp`), Short `GfXdvqw1w1E`, TikTok 18:00. Not verified: TikTok went live, Metricool IG+FB post 466597488 (20:45 Paris) published.
- By hand in Studio: Related video of the Short to the long; first comments on both (API 403); cross-link comments devlog 1 and 2 (texts given); end screen on the long.
- Not published: Threads, community post, Discord post (text given; attach `out/thumbs/nightfall-devlog-02-brand.jpg`). Playlist public only on "publica". Metricool: 4 posts left this month.
- Rule (owner, 14 Dec): `out/` is staging until approval; then move to Drive `2-shorts-rendered`, point `video_file` there, delete local. All renders moved; thumbnails still in `out/thumbs`.
- Open approvals (not caused by the move): `lyra-short` source 640x360 and unapproved; `reel-ac-short` approval stale; `workshop-promo-02/03` unapproved.
- Next: devlog 3 per `docs/devlog_bootcamp.md` (announced: first enemies). Python with faster-whisper: `.venv\Scripts\python.exe`.
- YouTube OAuth token expired at 8 days before: the Google app is probably in "Testing" (not checked).
- Uncommitted on purpose: `data/social_stats.json`, `tools/social_stats.py` (not mine, not reviewed).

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
- Stats review (1 Dec) saved in `docs/stats_review_2026-12-01.md` (first with Facebook; Metricool now has retention and skip rate). TikTok live check (1 Dec): 6 posts, 263 views (Metricool 436 counts deleted posts); Necromunda 30 Nov is live (71 views). Owner to check Account status for `7711299209886059798` (0 views, delete if no notice) and confirm the 25 Nov curves promo (244 views) was deleted. Threads reviewed (148 views, 1 follower): images with hook plus YouTube link, several tags, no videos; owner deletes the duplicates and Story-link posts by hand (no delete tool). Re-measure 7 Dec. Threads not pulled.
- 3 Dec 2026: State Alias Short `hdV5bEUChys` is public; TikTok and Facebook were scheduled but Instagram was missing, so the Reel was scheduled in Metricool (id 453034006, 19:55 Paris, caption links the YouTube video, collaborators ffman22 and serberox). iAnimate and Unreal posted about the workshop and tagged the owner; baseline and next checks in `docs/instagram_visits_tracking.md` (re-pull 4 Dec). The local-session work was not in this checkout.
- Reference Short analysis (J0UkQu53Lso, format lessons only) in `docs/analysis/`.
- Kit 0.5.1 recorded (agents-office 0.2.1 fix): on the PC start a new session so install-mods pulls the plugin, then retry `/agentes-office`.
- Open: yt-dlp vs never-rip rule; Drive for Desktop missing, media not synced.
- Older: YouTube API audit (`q-yt-audit`); Instagram highlights; ffman22 collaborator invites; plan in `docs/instagram_plan.md`.
- 29 Nov 2026: `related_video` and `hook_text` added (template, curves-short, approval sheet). Pending: owner approves the sheet for curves Short (`f-_v3SD4Kv8`: Related Video to `CYHdjr9YwV0`, hook text), then set the link in Studio by hand. `approval.py check curves-short` already fails here (render and thumbnail missing in the cloud; the video was re-cut 28 Nov), so rebuild before the sheet. Check live which long copy is `CYHdjr9YwV0` before any delete or retitle.

- 1 Dec 2026: tutorial outline and `spec.json` for `character-import-tutorial` drafted (English video). Owner to confirm assumptions (Mixamo, IK bones, Unreal version) and approve outline; then narration and click-by-click script.
- 1 Dec 2026: shot list S00-S101 written (improvised narration). Overlays are built from take transcripts after recording.
- 4 Dec 2026: devlog #1 script drafted in `docs/devlog_bootcamp.md`; owner answers open questions (language, next skill, name) and records the list, then manifest and render.
- 4 Dec 2026: devlog reworked to full video plus companion Short (`docs/devlog_bootcamp.md`).
- 4 Dec 2026: Night Runners title, English, playlist and Discord text drafted in `docs/devlog_bootcamp.md`; only the next skill question is open.
- 4 Dec 2026: first room design and slide tease recorded in `docs/devlog_bootcamp.md`; no open questions. Next: owner records the clips, then manifest.
- 4 Dec 2026: game renamed Nightfall District in `docs/devlog_bootcamp.md`.
- 7 Dec 2026: devlog #1 art approved by the owner (banner 16:9 and thumbnail A). Pending: upload the art to Drive, owner records the clips, then manifest and render.
- 8 Dec 2026: devlog #1 full video planned as a YouTube Premiere (Studio, by hand) with a Discord showcase post; Premiere date and time pending the owner.
- 8 Dec 2026: player skin chosen: Hunter Hope. Remaining art question: redo banner/thumbnail with the real skin only after the owner checks Epic's policy; needs a clean capture (no lobby UI).
- 9 Dec 2026: devlog #2 (slide pickup and the block) drafted in `docs/devlog_bootcamp.md`; owner confirms real state, records the list, then manifest. Metricool plan has 5 posts left this month (monthly reset).
- 11 Dec 2026: devlog #2 real recording analysed (Gemini transcript in `docs/analysis/devlog02_transcript.md`); edit plan and Short in `docs/devlog_bootcamp.md`. Pending: Playthroughs clips in Drive, owner confirms title, then manifest. Owner has a PC session working the same assets.
- 11 Dec 2026: devlog 2 long (`out/nightfall-devlog-02.mp4`, 5:21) and Short (`out/nightfall-devlog-02-short.mp4`) rendered, rights gate passes, approval sheet generated. Pending: owner review of both, thumbnail and vertical cover for devlog 2, publish date and Premiere time, title confirmation. The intro promises a "quest system"; the video shows the melee mission only (labelled "mission system").
12 Dec 2026: devlog 2 Corrected video, thumbnail, vertical cover, manifests (publish_at 13 Dec) and approval sheet ready; waiting for the owner's approval before upload. Then: upload long and Short by API, thumbnails and playlist, Premiere in Studio, 3 Metricool posts for 13 Dec 18:00 with the watch URL, `related_video` on the Short.
12 Dec 2026: devlog 2 uploaded. Long `umiuaSD9CyI` (private, Premiere 13 Dec 18:00 Paris set in Studio, thumbnail and playlist UEFN Pro Bootcamp set), Short `GfXdvqw1w1E` (private, publishAt 13 Dec 18:00 UTC, thumbnail set; related_video to the Premiere and first comments still by hand). TikTok scheduled directly in TikTok Studio for 13 Dec 18:00 (GMT+1) with the vertical cover, caption with https://youtu.be/umiuaSD9CyI. Pending: Instagram Reel plus Facebook in ONE Metricool post (Metricool needs a sign-in; Short and cover are in the owner's Drive folder 1NRcQxSTfEW9TVoerY2d4WomepDilPmK7).

- 14 Dec: devlog 1 and 2 renders moved to Drive and removed from `out/` (see decisions). Superseded `out/nightfall-devlog-02.mp4` (165 MB) still local, not on Drive.
- 14 Dec: all renders moved to Drive, manifests point to G: paths. Open (not caused by the move): lyra-short source is 640x360 and has no approval; reel-ac-short approval is stale (metadata changed); workshop-promo-02/03 have no approval.
