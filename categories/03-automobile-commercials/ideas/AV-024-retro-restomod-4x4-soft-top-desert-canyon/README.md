# AV-024: The Heritage Sand-Beige Restomod 4x4 Canyon Cruise

Category: Automobile and Vehicle Commercials
Subcategory: Restomods & Heritage 4x4
Concept ID: AV-024
Target Audience: Bespoke 4x4 collectors and desert-overland enthusiasts aged 28–60
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Rolling gently along a sunlit red-rock canyon trail (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steers a restored sand-beige vintage 4x4 (`@PRODUCT_REFERENCE`) with rolled-up canvas sides smoothly past towering sandstone walls.

## Creative Objective

Blend classic analog utility charm with sunlit desert expedition freedom.

## Why This Concept Works

Heritage steel wheels and rolled canvas tops against red sandstone deliver timeless tactile warmth.

## Visual Hook

Fine red desert dust trails softly behind steelie wheels as a restored sand-beige heritage 4x4 cruises past warm sandstone cliffs.

## Required References

- `@PERSON_REFERENCE`: Driver (`@PERSON_REFERENCE`) wearing a clean olive canvas field jacket and tortoiseshell sunglasses.
- `@PRODUCT_REFERENCE`: Bespoke sand-beige restored vintage 4x4 utility truck (`@PRODUCT_REFERENCE`) with rolled-up canvas safari top, steelie wheels, and chrome round mirrors.
- `@LOCATION_REFERENCE`: Sunlit red-rock desert canyon dirt track at golden hour (`@LOCATION_REFERENCE`) with warm sandstone cliffs behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver (`@PERSON_REFERENCE`) wearing a clean olive canvas field jacket and tortoiseshell sunglasses)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit red-rock desert canyon dirt track at golden hour (`@LOCATION_REFERENCE`) with warm sandstone cliffs behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bespoke sand-beige restored vintage 4x4 utility truck (`@PRODUCT_REFERENCE`) with rolled-up canvas safari top, steelie wheels, and chrome round mirrors)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm side-tracking shot framing `@PERSON_REFERENCE` relaxed at the classic thin-rimmed wheel of `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera pulls slightly wider to show the full sand-beige silhouette cruising beneath glowing sandstone cliffs.

## Main Production Prompt

### A. Video Objective
Blend classic analog utility charm with sunlit desert expedition freedom.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver (`@PERSON_REFERENCE`) wearing a clean olive canvas field jacket and tortoiseshell sunglasses interacting naturally with Bespoke sand-beige restored vintage 4x4 utility truck (`@PRODUCT_REFERENCE`) with rolled-up canvas safari top, steelie wheels, and chrome round mirrors.

### D. Environment, Physical Geography & Prop Continuity
Sunlit red-rock desert canyon dirt track at golden hour (`@LOCATION_REFERENCE`) with warm sandstone cliffs behind. Fixed spatial positions throughout.

### E. Cinematography
50mm stabilized tracking shot alongside the open driver cabin, 24fps.

### F. Lighting
Rich 3900K golden desert afternoon sun backlighting light red dust plumes behind rear tires.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm side-tracking shot framing `@PERSON_REFERENCE` relaxed at the classic thin-rimmed wheel of `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera pulls slightly wider to show the full sand-beige silhouette cruising beneath glowing sandstone cliffs.

### H. Audio
Warm classic V8 idle-cruise rumble, gentle gravel crunch under tall tires, and soft canyon breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid modern oversized alloy rims, garbled license plates, shifting canvas roof, or distorted driver.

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
- **Duration:** 15 seconds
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
