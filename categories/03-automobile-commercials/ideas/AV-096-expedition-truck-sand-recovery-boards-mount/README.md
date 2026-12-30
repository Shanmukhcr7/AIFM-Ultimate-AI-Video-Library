# AV-096: The Quick-Release Recovery Boards Desert Rack Snap

Category: Automobile and Vehicle Commercials
Subcategory: Overlanding & Off-Road Gear
Concept ID: AV-096
Target Audience: Desert overlanders, 4x4 modifiers, and expedition travelers aged 24–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Stopped beside a sandy desert trail (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` twists two quick-release anodized pins on a matte-black bed rack (`@PRODUCT_REFERENCE`) and pulls a burnt-orange recovery board cleanly free.

## Creative Objective

Show fast, tool-free recovery-board deployment when desert sand gets deep.

## Why This Concept Works

Burnt-orange traction boards against sand and matte-black steel are an iconic overland visual signature.

## Visual Hook

Gloved fingers twist two anodized lock pins 90 degrees—sliding bright burnt-orange traction boards cleanly off a rugged side rack.

## Required References

- `@PERSON_REFERENCE`: Overlander (`@PERSON_REFERENCE`) wearing a dusty olive field shirt and leather work gloves.
- `@PRODUCT_REFERENCE`: Pair of burnt-orange reinforced traction recovery boards (`@PRODUCT_REFERENCE`) locked onto a matte-black side bed rack with twist-lock aluminum pins.
- `@LOCATION_REFERENCE`: Golden-hour desert sandstone trail overlook (`@LOCATION_REFERENCE`) with warm canyon shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Overlander (`@PERSON_REFERENCE`) wearing a dusty olive field shirt and leather work gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Golden-hour desert sandstone trail overlook (`@LOCATION_REFERENCE`) with warm canyon shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pair of burnt-orange reinforced traction recovery boards (`@PRODUCT_REFERENCE`) locked onto a matte-black side bed rack with twist-lock aluminum pins)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium 50mm shot as `@PERSON_REFERENCE` twists both anodized quick-release lock pins cleanly horizontal on `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides the top burnt-orange traction board smoothly off the steel studs ready for placement.

## Main Production Prompt

### A. Video Objective
Show fast, tool-free recovery-board deployment when desert sand gets deep.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Overlander (`@PERSON_REFERENCE`) wearing a dusty olive field shirt and leather work gloves interacting naturally with Pair of burnt-orange reinforced traction recovery boards (`@PRODUCT_REFERENCE`) locked onto a matte-black side bed rack with twist-lock aluminum pins.

### D. Environment, Physical Geography & Prop Continuity
Golden-hour desert sandstone trail overlook (`@LOCATION_REFERENCE`) with warm canyon shadows. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at rack shoulder height, 24fps.

### F. Lighting
Warm 4200K golden-hour desert sunlight making burnt-orange polymer teeth pop crisply.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium 50mm shot as `@PERSON_REFERENCE` twists both anodized quick-release lock pins cleanly horizontal on `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides the top burnt-orange traction board smoothly off the steel studs ready for placement.

### H. Audio
Crisp anodized pin twist clicks, textured polymer slide whisper, and dry desert afternoon breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bent rubbery boards, extra mounting studs, garbled molded board logos, or distorted gloves.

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
