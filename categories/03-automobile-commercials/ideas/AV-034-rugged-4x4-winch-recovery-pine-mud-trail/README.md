# AV-034: The Synthetic Winch Line & Forged Shackle Trail Anchor

Category: Automobile and Vehicle Commercials
Subcategory: Off-Road & Recovery Gear
Concept ID: AV-034
Target Audience: Overlanders, Jeep/4x4 builders, and off-roaders aged 24–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a misty forest logging trail (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unhooks a forged bronze recovery shackle from the front bumper (`@PRODUCT_REFERENCE`) of a rugged 4x4 and feeds synthetic grey winch rope cleanly outward.

## Creative Objective

Show authentic expedition recovery readiness and machined bumper hardware.

## Why This Concept Works

Real recovery-gear handling in misty pine woods builds instant credibility with serious off-roaders.

## Visual Hook

Gloved hands pull taut grey synthetic winch rope cleanly through a machined aluminum fairlead and lock a forged bronze shackle.

## Required References

- `@PERSON_REFERENCE`: Trail spotter (`@PERSON_REFERENCE`) wearing a weathered canvas jacket and heavy leather recovery gloves.
- `@PRODUCT_REFERENCE`: Heavy-duty satin-black steel front winch bumper (`@PRODUCT_REFERENCE`) on an olive 4x4 with recessed fairlead and forged bronze synthetic-rope recovery hook.
- `@LOCATION_REFERENCE`: Damp misty forest logging trail (`@LOCATION_REFERENCE`) with mossy pine trunks and deep mud ruts.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Trail spotter (`@PERSON_REFERENCE`) wearing a weathered canvas jacket and heavy leather recovery gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Damp misty forest logging trail (`@LOCATION_REFERENCE`) with mossy pine trunks and deep mud ruts)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy-duty satin-black steel front winch bumper (`@PRODUCT_REFERENCE`) on an olive 4x4 with recessed fairlead and forged bronze synthetic-rope recovery hook)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` unhooks the forged bronze shackle cleanly from the front tow loop of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` walks backward smoothly pulling taut grey synthetic rope cleanly through the machined aluminum fairlead.

## Main Production Prompt

### A. Video Objective
Show authentic expedition recovery readiness and machined bumper hardware.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Trail spotter (`@PERSON_REFERENCE`) wearing a weathered canvas jacket and heavy leather recovery gloves interacting naturally with Heavy-duty satin-black steel front winch bumper (`@PRODUCT_REFERENCE`) on an olive 4x4 with recessed fairlead and forged bronze synthetic-rope recovery hook.

### D. Environment, Physical Geography & Prop Continuity
Damp misty forest logging trail (`@LOCATION_REFERENCE`) with mossy pine trunks and deep mud ruts. Fixed spatial positions throughout.

### E. Cinematography
50mm low bumper-height cinema lens, 24fps, crisp metallic hardware focus.

### F. Lighting
Cool overcast misty forest daylight (5800K) catching bronze anodized shackle and braided grey rope.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` unhooks the forged bronze shackle cleanly from the front tow loop of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` walks backward smoothly pulling taut grey synthetic rope cleanly through the machined aluminum fairlead.

### H. Audio
Crisp forged steel shackle clink, smooth synthetic rope fairlead whisper, and wet forest boot steps. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid rusted frayed steel cables snapping, deformed bumpers, extra tow hooks, or distorted gloves.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
