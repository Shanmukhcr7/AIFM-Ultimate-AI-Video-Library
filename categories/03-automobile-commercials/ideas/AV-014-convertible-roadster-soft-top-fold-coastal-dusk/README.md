# AV-014: The Navy Canvas Roadster Soft-Top Dusk Drop

Category: Automobile and Vehicle Commercials
Subcategory: Convertibles & Grand Tourers
Concept ID: AV-014
Target Audience: Grand-touring buyers and open-air weekend drivers aged 28–60
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked overlooking calm golden Mediterranean waters (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses the console toggle of a green two-seat roadster (`@PRODUCT_REFERENCE`), lowering its navy canvas soft-top smoothly into the rear tonneau.

## Creative Objective

Sell effortless open-air transition and timeless roadster proportions.

## Why This Concept Works

Watching a tailored canvas roof fold away cleanly against a golden sea sunset creates instant escapism.

## Visual Hook

At a golden sea-wall overlook, a tailored navy canvas roadster roof folds smoothly backward behind tan leather headrests.

## Required References

- `@PERSON_REFERENCE`: Driver (`@PERSON_REFERENCE`) wearing a tailored cream linen jacket seated calmly behind a wood-rimmed steering wheel.
- `@PRODUCT_REFERENCE`: British-racing-green two-seat convertible roadster (`@PRODUCT_REFERENCE`) with tailored navy woven canvas soft-top and brushed aluminum windshield surround.
- `@LOCATION_REFERENCE`: Scenic limestone Mediterranean sea-wall overlook at golden sunset (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver (`@PERSON_REFERENCE`) wearing a tailored cream linen jacket seated calmly behind a wood-rimmed steering wheel)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Scenic limestone Mediterranean sea-wall overlook at golden sunset (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (British-racing-green two-seat convertible roadster (`@PRODUCT_REFERENCE`) with tailored navy woven canvas soft-top and brushed aluminum windshield surround)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Three-quarter 50mm shot as the front header latch releases and the navy canvas soft-top of `@PRODUCT_REFERENCE` begins folding smoothly backward.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the canvas roof stows flush behind `@PERSON_REFERENCE` as warm ocean sunset light fills the tan leather cabin.

## Main Production Prompt

### A. Video Objective
Sell effortless open-air transition and timeless roadster proportions.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver (`@PERSON_REFERENCE`) wearing a tailored cream linen jacket seated calmly behind a wood-rimmed steering wheel interacting naturally with British-racing-green two-seat convertible roadster (`@PRODUCT_REFERENCE`) with tailored navy woven canvas soft-top and brushed aluminum windshield surround.

### D. Environment, Physical Geography & Prop Continuity
Scenic limestone Mediterranean sea-wall overlook at golden sunset (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on smooth three-quarter rear-to-side arc, 24fps.

### F. Lighting
Warm golden sunset rim light (3900K) catching British-racing-green metallic flake and brushed aluminum trim.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Three-quarter 50mm shot as the front header latch releases and the navy canvas soft-top of `@PRODUCT_REFERENCE` begins folding smoothly backward.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the canvas roof stows flush behind `@PERSON_REFERENCE` as warm ocean sunset light fills the tan leather cabin.

### H. Audio
Whisper-quiet electric hydraulic roof mechanism, gentle latch tuck click, and soft Mediterranean waves below. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid torn crumpled canvas fabric, crooked windshield frame, garbled license plates, or distorted passenger.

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
