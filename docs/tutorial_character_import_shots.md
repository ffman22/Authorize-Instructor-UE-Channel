# Shot list: Character import tutorial (record on the fly, cut by shot)

Companion of `docs/tutorial_character_import.md`. Narration is improvised in English; this list only fixes where each take starts and ends. Total about 60:00.

## Recording rules
1. One shot = one take, 1-4 min (the longest, 4 min, is only chapter 4's). If you slip, stop, wait 3 s in silence, say "again" and restart the shot from its start; no need to restart the whole video.
2. Start every take by saying the shot ID aloud ("S42"), then 2 s of silence. The editor finds takes by waveform. Claude can later transcribe and cut by that.
3. Every shot has a **State in** and a **State out**. Before a take, load the State in; at the end, stop on the State out and hold 3 s. That is the cut point.
4. After each good take, save the Unreal project as a snapshot (copy the folder to `Snap_S42`, or version control). Shots that fail restart from the last snapshot, so the next shot always starts from a known state.
5. Narrate each click as: where (menu or panel), what (button or field), value, why. Say the value aloud even if the overlay shows it.
6. Keep the editor at one resolution (1080p or higher, no SD) and the same layout in all shots.
7. Record order does not have to match video order: record S00 and S01 last.

## Chapter 0: Opening, three results (0:00-0:35)
Order of the three results, most to least eye-catching: 1 gameplay, 2 physics, 3 root and IK bones.
| Shot | Time | Content | State out |
|---|---|---|---|
| S00 | 0:00-0:10 | Result 1 (hook): gameplay of the imported Mixamo character driven by real-time retargeting in the engine. Record at the end, with the finished project | Character running in the level |
| S01 | 0:10-0:35 | Credibility reel, workshop pitch (Unreal for Animators, `UNREAL`), open loop: "three results by the end" | Empty editor, project open |

## Chapter 1: The three results (0:35-4:00)
No problem to fix here: each result shows the common tutorial setup next to this tutorial's. Record after the project is finished (snapshots S44 and S65 and the final level).
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S10 | 1:15 | Result 2: Physics Asset Editor or level with two ragdolls: default or common-tutorial Physics Asset vs the one built in chapter 6 | Simulate both, same drop or hit. Say it is the final result of the workshop; no judgment of the default | Both ragdolls resting |
| S11 | 1:10 | Result 3: animation Sequence editor (animation interface) with two copies of the character: imported as in common tutorials (no root, no IK bones) vs with root and IK bones | Show the skeleton tree and the same animation on both; point at the extra bones | Both skeleton trees visible, animation paused |
| S12 | 1:00 | Same | Context for IK: what root and IK bones are and which advanced systems (locomotion, foot IK, weapon hand IK, clean retargeting) need them. Then the roadmap of the chapters | Skeleton Editor closed |

## Chapter 2: Import (4:00-11:00)
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S20 | 1:30 | Mixamo site open | Pick the character, download FBX settings (format, skin, pose), say what each setting does | File in Downloads |
| S21 | 2:30 | Empty Content Browser folder | Import FBX: Skeletal Mesh, Skeleton, mesh options, materials and textures | Import dialog still open, options set |
| S22 | 1:30 | Dialog open | Animation options, Convert Scene, Force Front X Axis, Use T0 as ref pose, press Import | Assets imported |
| S23 | 1:30 | Assets imported | Show the generated assets, check scale and orientation in the viewport, fix materials | **Snap_S23** |

## Chapter 3: Skeleton inspection (11:00-16:00)
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S30 | 2:30 | Snap_S23 | Open the Skeleton Editor, read the bone hierarchy, show there is no root | Hierarchy expanded |
| S31 | 2:30 | Mannequin skeleton open next to it | Compare with the Mannequin: root, IK bones and their parents | **Snap_S31** |

## Chapter 4: Fix the hierarchy in the engine (16:00-26:00)
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S40 | 1:30 | Snap_S31 | Enable the skeleton editing tools, open the tool, explain the workflow | Tool active, nothing changed |
| S41 | 2:30 | Tool active | Add `root`, re-parent `Hips`, check transforms | **Snap_S41** |
| S42 | 2:00 | Snap_S41 | Add `ik_foot_root`, `ik_foot_l`, `ik_foot_r`, match to the foot bones | **Snap_S42** |
| S43 | 2:30 | Snap_S42 | Add `ik_hand_root`, `ik_hand_gun`, `ik_hand_l`, `ik_hand_r` | **Snap_S43** |
| S44 | 1:30 | Snap_S43 | Save, check the skeleton, play a test animation to prove nothing broke | **Snap_S44** (main project state from here) |

## Chapter 5: Blender option (26:00-30:00)
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S50 | 2:30 | Blender with the Mixamo FBX | Add the `root` bone, parent `Hips`, apply transforms | Armature ready |
| S51 | 1:30 | Armature ready | Export FBX settings, re-import in Unreal and compare with the in-engine fix | Back to Snap_S44 |

## Chapter 6: Physics Asset (30:00-42:00)
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S60 | 2:00 | Snap_S44 | Create the Physics Asset, generate bodies, explain the options | Bodies generated |
| S61 | 2:30 | Bodies generated | Fix body sizes and overlaps, remove unneeded bodies | **Snap_S61** |
| S62 | 2:00 | Snap_S61 | Constraints: spine and neck, angular limits | **Snap_S62** |
| S63 | 2:00 | Snap_S62 | Shoulders, elbows, wrists limits | **Snap_S63** |
| S64 | 1:00 | Snap_S63 | Hips, knees, ankles limits | **Snap_S64** |
| S65 | 1:30 | Snap_S64 | Mass distribution, damping, stiffness; simulate in the editor | **Snap_S65** |
| S66 | 1:00 | Snap_S65 | Gameplay test: ragdoll on hit; show before vs after | Ragdoll on the floor |

## Chapter 7: Retargeting, manual mode with three assets (42:00-49:00)
The three assets: source IK Rig (Mannequin, created almost automatically), target IK Rig (Mixamo), IK Retargeter.
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S70 | 1:30 | Snap_S65, Animation Sample Project Mannequin available | Source IK Rig for the Mannequin: auto-created, check its chains. Say viewers get the Mannequin from the Animation Sample Project | **Snap_S70** |
| S71 | 2:00 | Snap_S70 | Target IK Rig for the Mixamo character: new asset, retarget root, solver, goals | **Snap_S71** |
| S72 | 2:00 | Snap_S71 | Retarget chains: spine, arms, legs, head, fingers; names must match the source | **Snap_S72** |
| S73 | 1:30 | Snap_S72 | Third asset: the IK Retargeter, source and target, retarget pose alignment | **Snap_S73** |

## Chapter 8: Real-time retargeting (49:00-52:00)
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S80 | 1:30 | Snap_S73 | AnimBP with Retarget Pose From Mesh, Mannequin as source | **Snap_S80** |
| S81 | 1:30 | Snap_S80 | Play the owner's workshop locomotion on the Mannequin and see the Mixamo character follow; short workshop call (a spoiler of the locomotion built there) | **Snap_S81** |

## Chapter 9: Offline retargeting and one-click mode (52:00-57:30)
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S90 | 2:30 | Snap_S81 | Offline: Export Animations from the IK Retargeter; fix sliding, floating, twisted limbs | Exported animations |
| S91 | 2:00 | Fresh copy of the Mixamo character with no rigs (set up off camera) | One-click mode: auto-setup the rigs and retargeter in one step, then the edits it needs (chains, pose). Verify the exact menu path in 5.8 | One-click result working |
| S92 | 1:00 | Same | Why both modes exist: one-click for characters that retarget easily, manual three-asset mode when the character needs hand steps | Both results side by side |

## Chapter 10: Why it matters and ending (57:30-60:00)
| Shot | Length | State in | Do and say | State out |
|---|---|---|---|---|
| S100 | 1:30 | Exported animations | Transferred animations with and without root and IK bones; locomotion and foot IK now work | Side by side frozen |
| S101 | 1:00 | Same | Result again, stress test, workshop pitch, comment `UNREAL` | End |

## Overlays
Claude builds the click-by-click overlay list from the take transcripts after recording (one line per click), using the shot IDs.
