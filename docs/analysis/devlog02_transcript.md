# Devlog #2 source analysis (Gemini, 11 Dec 2026)

Source files in Drive folder `Devlog_02`: `UEFN_Video_withOutro.mp4` (4:43, owner's voice, already includes the outro), `Intro_Devlog_02_part1.wav`, `Intro_Devlog_02_part2.wav` (owner's intro voiceover). Playthrough clips for intro/outro: not seen yet. Text only; media stays in Drive.

## Intro voiceover (not yet in the video)
- part1: "This is the week two of the Metroidvania that I'm building in UEFN Pro Bootcamp."
- part2: "By the end of the video, you will learn how I created the 2.5D Metroidvania camera style, how to create a checkpoint system to work with my save room that can save the state of the sessions on the island, and I will show at the end how I created the quest system to track missions and tutorials. In this case, I will show how I built it for working with my melee tutorial training."

## Main video (English, speech-to-text; fix names on review)
| Time | Said |
|---|---|
| 00:01 | New version of the level, more art. Created a save room system, from a room template in the prefabs. |
| 00:20 | Save room has a basic platform and the save room device (the machine with the checkpoint system). |
| 00:30 | It stores the state of the level, player and positions; in the future quest completion and progress. |
| 00:40 | The save room system is used in Verse. |
| 01:11 | The save machine was made with Canvas (AI description, converted to 3D, animated; crystal separated to animate in game; rest from UEFN assets). |
| 01:50 | Spaces for the jumps. The crystal is a power-up that gives a pickup. |
| 02:00 | Ability pickup system built with the save crystal; trigger plus ability granter plus ability component system. |
| 02:30 | No tutorial yet for slide and dash; added later. Small challenge. Tutorial mission: train on a dummy: punch, push enemies, combo by holding punch. |
| 03:00 | That is all for now; detailed tutorials after the devlog and Pro Bootcamp end. |
| 03:20 | Restart the minigame; save system saves progress. Jump on collapsing platforms: instead of killing you, they return you to the previous checkpoint and cost 10 HP. |
| 03:50 | Pick up dash and slide; use slide. Tutorial with the mission: punch, push, hits unlock the doors. |
| 04:20 | Next week: enemies to fight with the normal punch. Subscribe and comment UNREAL. |

## Key moments (Gemini)
| Section | Moment | Start | End |
|---|---|---|---|
| Body | Level overview and save room (art, prefab, Verse persistence, Canvas 3D asset) | 00:00 | 01:47 |
| Body | Editor logic: crystal pickup, trigger, ability granter, Verse (ability_component, ability_manager_component) | 01:48 | 02:30 |
| Body | Editor fly-through: slide/dash challenge and melee dummy room | 02:31 | 03:25 |
| Body | Gameplay: save at the machine, collapsing platforms over lava | 03:26 | 03:50 |
| Body | Gameplay: slide pickup | 03:50 | 03:52 |
| Body | Gameplay: slide under the block, last collapsing platform | 03:52 | 04:06 |
| Body | Gameplay: melee dummy mission, doors unlock | 04:07 | 04:25 |
| Outro | Next week enemies, subscribe, comment UNREAL | 04:26 | 04:43 |
