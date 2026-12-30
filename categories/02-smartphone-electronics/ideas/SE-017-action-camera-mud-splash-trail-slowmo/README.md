# SE-017: The Rugged Action Camera Mountain-Trail Mud Splash

Category: Smartphone and Electronics Advertisements
Subcategory: Action Cameras & Optics
Concept ID: SE-017
Target Audience: Outdoor athletes, mountain bikers, and adventure creators aged 18–38
Recommended Platform: YouTube Shorts / TikTok / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Mounted low beside a damp pine forest singletrack (`@LOCATION_REFERENCE`), a rugged action camera (`@PRODUCT_REFERENCE`) takes a crisp spray of mud and water droplets that slide cleanly off its hydrophobic lens cover.

## Creative Objective

Prove rugged impact resistance and hydrophobic lens clarity in harsh outdoor conditions.

## Why This Concept Works

Watching dirt and water physically hit and roll off the lens creates visceral proof of durability in under 10 seconds.

## Visual Hook

A burst of dark forest mud and water droplets splashes across the front glass lens guard—then beads off cleanly.

## Required References

- `@PRODUCT_REFERENCE`: Compact rugged matte-black action camera (`@PRODUCT_REFERENCE`) with circular hydrophobic glass lens guard and titanium mounting latch.
- `@LOCATION_REFERENCE`: Damp pine forest singletrack dirt trail (`@LOCATION_REFERENCE`) with mossy stones and low morning mist.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Damp pine forest singletrack dirt trail (`@LOCATION_REFERENCE`) with mossy stones and low morning mist)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact rugged matte-black action camera (`@PRODUCT_REFERENCE`) with circular hydrophobic glass lens guard and titanium mounting latch)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low ground-level shot of `@PRODUCT_REFERENCE` anchored solidly beside wet trail stones as a sudden spray of fine mud droplets and water beads arcs past and splashes the hydrophobic lens guard.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, droplets bead and slide cleanly down the curved lens guard leaving `@PRODUCT_REFERENCE` intact and sharp in crisp forest light.

## Main Production Prompt

### A. Video Objective
Prove rugged impact resistance and hydrophobic lens clarity in harsh outdoor conditions.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Compact rugged matte-black action camera (`@PRODUCT_REFERENCE`) with circular hydrophobic glass lens guard and titanium mounting latch.

### D. Environment, Physical Geography & Prop Continuity
Damp pine forest singletrack dirt trail (`@LOCATION_REFERENCE`) with mossy stones and low morning mist. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at 24fps crisp motion, low ground-level locked-off hero angle.

### F. Lighting
Overcast cool forest daylight (5800K) with crisp specular reflection across the circular glass lens.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low ground-level shot of `@PRODUCT_REFERENCE` anchored solidly beside wet trail stones as a sudden spray of fine mud droplets and water beads arcs past and splashes the hydrophobic lens guard.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, droplets bead and slide cleanly down the curved lens guard leaving `@PRODUCT_REFERENCE` intact and sharp in crisp forest light.

### H. Audio
Crisp gravel tire rush, sharp wet mud patter against metal/glass, and ambient pine wind. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid deformed camera body, cracked lens glass, floating mount, unnatural slow-motion smear, or text overlays.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
