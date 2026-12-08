# Tutorial: Character import, skeleton fixes, ragdoll and retargeting (Unreal Gold Instructor revalidation)

Status: draft outline for the owner. Not recorded. `videos/character-import-tutorial/spec.json` is gate 0 (unchecked).
Language: English for everything in the video (narration, overlays, title, description). Chat stays Spanish.
Length: about 59-60 min (a little shorter is fine). Tutorial mode: every click is named and shown as an overlay. This overrides the 12-16 min long format in `docs/script_format.md`; the result-first opening, credibility reel, workshop pitch and "visual change every 15 s" still apply.
Keyword: `UNREAL`. Workshop link in the first two description lines.

## Assumptions to confirm (owner dictation was speech-to-text)
- "examen" read as Mixamo character ("the Mixamo character" in the retarget part).
- "Haiku" read as IK (IK bones: `ik_foot_root`, `ik_foot_l/r`, `ik_hand_root`, `ik_hand_gun`, `ik_hand_l/r`; "Haiku rig" = IK Rig).
- Retarget direction (confirmed): Mannequin animations to the Mixamo character. Source: the UEFN Mannequin playing one of the owner's workshop locomotion sets (a spoiler of the workshop, with a short workshop call during the retargeting chapters). Same skeleton as the UE5 Mannequin (owner), so the setups carry over almost unchanged. Viewers get the Mannequin from the Animation Sample Project.
- Unreal version (confirmed): 5.8. The owner works alone, no MCP needed.

## Timeline (about 59 min)
| Time | Chapter | Content |
|---|---|---|
| 0:00-0:03 | Hook | Gameplay clip: the imported Mixamo character driven by real-time retargeting in the engine. Text: "Import any character in Unreal" |
| 0:03-0:10 | Open loop | "Three results by the end: live retargeted gameplay, a ragdoll that feels human, and a skeleton ready for advanced systems" |
| 0:10-0:23 | Credibility reel | 11-13 s sizzle (project reel), no bio pause |
| 0:23-0:35 | Workshop pitch | Unreal for Animators, link and `UNREAL` |
| 0:35-4:00 | 1. The three results | Result 2: Physics Asset simulated vs default or common-tutorial one; result 3: animation Sequence editor, character imported as in common tutorials (no root, no IK bones) vs with root and IK bones. Then IK context and roadmap. Result 1 (gameplay with real-time retargeting) is the hook. Order: gameplay, physics, root and IK (most to least eye-catching) |
| 4:00-11:00 | 2. Import | Download settings from Mixamo, FBX import dialog option by option (Skeletal Mesh, Skeleton, Import Mesh, Import Animations, Convert Scene, Force Front X Axis, Use T0 as ref pose, Normals, Materials), what the imported assets are, check scale and orientation |
| 11:00-16:00 | 3. Skeleton inspection | Open Skeleton Editor, read the hierarchy, compare with the Mannequin, show where root and IK bones should live, bone naming convention |
| 16:00-26:00 | 4. Fix the hierarchy in the engine | Add `root` at the top and re-parent `Hips`; add IK bones (`ik_foot_root`, `ik_foot_l/r`, `ik_hand_root`, `ik_hand_gun`, `ik_hand_l/r`) with correct transforms and parents; match them to the foot/hand bones; verify with a test animation. Overlay each click and each field value |
| 26:00-30:00 | 5. DCC option (Blender) | Add the `root` bone in Blender (armature, edit mode, extrude, parent Hips, apply transforms), export FBX with the right settings, re-import and compare. Explain why root is the one that matters most |
| 30:00-42:00 | 6. Physics Asset | Generate bodies, choose primitive and weights, fix body sizes and overlaps, set mass distribution, build constraints, angular limits per joint (spine, neck, shoulders, elbows, knees), stiffness and damping, disable self-collision where needed, simulate in the Physics Asset Editor, tune until it feels human, not a rag doll; then a gameplay test with ragdoll on hit |
| 42:00-49:00 | 7. Manual retargeting setup | The three assets: source IK Rig (UEFN Mannequin, created almost automatically), target IK Rig (Mixamo) with retarget root, solver, goals, matching chains, then the IK Retargeter and its retarget pose |
| 49:00-52:00 | 8. Real-time retargeting | AnimBP with Retarget Pose From Mesh; the owner's workshop locomotion drives the Mixamo character (spoiler and short workshop call) |
| 52:00-57:30 | 9. Offline retargeting and one-click mode | Export Animations and fixes; one-click mode with its edits; why both modes exist (easy characters vs hand steps) |
| 57:30-59:00 | 10. Why the fixes matter | Compare transferred animations with and without root and IK bones |
| 59:00-60:00 | Ending | Result again, stress test, workshop pitch, comment `UNREAL` |

## Overlay plan (editing)
- Fixed step counter bottom-left: "Chapter 4 - Step 7/12".
- Every click gets an overlay: menu path ("Right-click > Skeleton > Add Bone"), the exact field and value, and a highlight ring on the clicked UI element.
- Key shortcuts as key-cap overlays; zoom on small fields, then back to the viewport.
- Chapter title card of 2 s only; no static panel over 2 s.
- Chapters in the YouTube description; on-screen "Common mistake" callouts for every known pitfall.
- Overlay list per chapter is generated from the final script, one line per click.

## Before recording
1. Owner confirms assumptions and Unreal version, and approves this outline.
2. Claude writes the narration script and the click-by-click step list per chapter (English), Gemini for first drafts.
3. Gates from `docs/research_rules.md`: spec checked, 3-5 title options with 3-4 overlay texts, thumbnail contact sheet, approval sheet. Nothing uploaded until the owner says "publica".
4. Screen recording at 1080p or higher (no SD); assets stay on Drive.
