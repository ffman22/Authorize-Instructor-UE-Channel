# Asset catalog: what already exists

Check this before designing, drawing or rendering any card, cover, logo, overlay or splash. If it is listed, use it as is. Build only what is missing, then add a row here in the same change. Drive folder IDs: `drive_catalog.md`. Last inventory: 30 Nov 2026.

## Owner's editables (Drive `6-EditableAssets`, local `out/Assets/`)
| File | What it already has |
|---|---|
| `Comment_UnrealZero_Workshop_Promo` (PSD, 1053x699, transparent) | iAnimate "i" logo with `ianimate.net`, plus "COMMENT UNREALZERO FOR MORE INFORMATION." Used under the video on workshop Shorts (manifest `lower_card`) |
| `Template_Thumb_vertical_WorkshopPromo` (PSD, 1536x2752) | Backgrounds (layers 1-3), top title (4), UNREALZERO block centred (6) and left (9), gold face + UE badge (10) |

List layers with `tools/psd_layers.py <file>`.

## Brand images (`data/brand/`, masters on Drive `7-Brand`)
| File | What it is |
|---|---|
| `ianimate-i.png` | iAnimate "i" only, no wordmark |
| `watermark-150-ue.png`, `watermark-150-u.png`, `watermark-150.png` | Gold face badges (150 px; the large badge is in the PSD template) |
| `unreal-authorized-instructor-gold.jpg` | Unreal Authorized Instructor badge |
| `ac-shadows-logo.png`, `necromunda-logo.png` | Game logos |
| `carlo-portrait.jpg`, `carlo-intro-card.jpg`, `story-intro-9x16.jpg` | Portrait and intro cards |
| `out/banner/` | Channel banner, Facebook cover, watermark previews |

## Finished covers (`out/thumbs/`)
- `<id>-brand.jpg`: cover per video, from `tools/channel_thumbs.py` (settings in `data/brand/thumbs.json`).
- Names ending `Youtube`, `youube`, `_v2` or `Insta-Youtube`: extra finished variants (workshop promos 01-04, curves long). `workshop-promo-04-brand -Youtube.jpg` has the title, the iAnimate block bottom left and the face badge bottom right. `channel_thumbs.py` does not write these names: do not overwrite or delete them.
- `previous/`: replaced versions.

## Animations in `tools/build_video.py`
| Piece | What it does |
|---|---|
| `cta.type` `workshop` | Default end card for workshop ads (owner's choice): UNREALZERO comment box typed and sent, with the owner's face badge below (template layer 10) |
| `cta.type` `full`, `soon`, `series` | Subscribe click and bell; `series` reads SUBSCRIBE FOR MORE content like this (series Shorts, no long video) |
| `cta.type` `social_full`, `social_soon`, `social_live` | Follow plus keyword comment box |
| `draw_subscribe()`, `bell_icon()` | Subscribe button and bell, reusable |
| `make_cta_overlay()` | Red card with the iAnimate "i" (static `cta` card) |
| `add_lower_block()` | Manifest `lower_card`: a PSD name in `out/Assets/`, its visible layers under the video for the whole cut |

## Renders
- `out/<id>.mp4`: current render with splash; `out/<id>-nosplash.mp4`: without it.
- `out/post-ready/tiktok/`, `out/post-ready/facebook/`: files made for upload. A file here can be older than `out/<id>.mp4`: compare dates before posting.

## Episode covers from editor screenshots
- `out/thumbs/ue5-secret-01-state-aliases-brand.jpg`: "STATE ALIAS" cover, 30 Nov 2026 draft with the messy graph (`out/Assets/ue5-secret-01-state-graph.webp`). `channel_thumbs.py` options `image` and `inset` build it. Waiting for the clean-graph screenshot (result first).

## Music
- `data/clips/music/audiocopper-upbeat-dance-pop-642415.mp3`: Upbeat Dance Pop by AudioCopper, Pixabay (royalty free, https://pixabay.com/music/dance-upbeat-dance-pop-642415/). Owner's pick for the series Shorts; mixed by `tools/compose_short.py` (quiet under voice, louder over speed-ups).
- `data/clips/music/miromaxmusic-dubstep-no-copyright-642579.mp3`: dubstep by miromaxmusic (royalty free, owner's statement 8 Dec 2026; licence page not opened by Claude). Owner's pick for the Nightfall District devlog.

## Nightfall District devlog (owner's art, 8 Dec 2026)
| File | What it is |
|---|---|
| `out/thumbs/nightfall-devlog-01-brand.jpg` | Approved devlog #1 thumbnail A, "METROIDVANIA IN UEFN" (1280x720) |
| `data/brand/nightfall/nightfall-banner.webp` | 16:9 banner: character, game logo, Pro Bootcamp badge (2000x1125) |
| `data/brand/nightfall/nightfall-logo.webp` | Game logo on dark navy, not transparent (1344x756) |
| `data/brand/nightfall/nightfall-background.webp` | Same art without the logo, badge kept (2000x1125) |
| `data/brand/nightfall/nightfall-logo-alpha.png` | Game logo with transparent background, cut from the navy logo |
