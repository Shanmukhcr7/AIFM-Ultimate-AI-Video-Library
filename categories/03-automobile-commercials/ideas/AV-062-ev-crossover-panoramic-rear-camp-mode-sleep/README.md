# AV-062: The Electric SUV Flat-Floor Camp Mode Stargazing

Category: Automobile and Vehicle Commercials
Subcategory: EV Adventure & Camp Mode
Concept ID: AV-062
Target Audience: Weekend campers, stargazers, and EV SUV buyers aged 22–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked at a silent desert overlook at dusk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sits comfortably inside the flat-floored camp-mode cabin of an electric SUV (`@PRODUCT_REFERENCE`) illuminated by soft warm interior reading lights.

## Creative Objective

Show zero-idle climate-controlled EV camping comfort in remote nature.

## Why This Concept Works

Flat-floor EV Camp Mode turns any electric SUV into a silent stargazing cabin.

## Visual Hook

Tailgate open to a deep blue desert twilight—a warm, climate-controlled EV lounge mattress overlooking endless quiet canyon stars.

## Required References

- `@PERSON_REFERENCE`: Camper (`@PERSON_REFERENCE`) wearing a cozy heather-oatmeal fleece pullover sitting relaxed inside the open rear cargo lounge.
- `@PRODUCT_REFERENCE`: Spacious pearl-silver electric SUV (`@PRODUCT_REFERENCE`) with open power tailgate, flat-folded rear seats fitted with a tailored charcoal camp mattress, and soft warm cabin reading light.
- `@LOCATION_REFERENCE`: Quiet high-desert overlook at deep blue twilight dusk (`@LOCATION_REFERENCE`) beneath emerging stars.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Camper (`@PERSON_REFERENCE`) wearing a cozy heather-oatmeal fleece pullover sitting relaxed inside the open rear cargo lounge)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet high-desert overlook at deep blue twilight dusk (`@LOCATION_REFERENCE`) beneath emerging stars)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Spacious pearl-silver electric SUV (`@PRODUCT_REFERENCE`) with open power tailgate, flat-folded rear seats fitted with a tailored charcoal camp mattress, and soft warm cabin reading light)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 35mm rear tracking shot approaching the glowing open tailgate of `@PRODUCT_REFERENCE` overlooking vast desert dusk.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` leans back comfortably against quilted pillows holding a warm mug as twilight deepens peacefully.

## Main Production Prompt

### A. Video Objective
Show zero-idle climate-controlled EV camping comfort in remote nature.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Camper (`@PERSON_REFERENCE`) wearing a cozy heather-oatmeal fleece pullover sitting relaxed inside the open rear cargo lounge interacting naturally with Spacious pearl-silver electric SUV (`@PRODUCT_REFERENCE`) with open power tailgate, flat-folded rear seats fitted with a tailored charcoal camp mattress, and soft warm cabin reading light.

### D. Environment, Physical Geography & Prop Continuity
Quiet high-desert overlook at deep blue twilight dusk (`@LOCATION_REFERENCE`) beneath emerging stars. Fixed spatial positions throughout.

### E. Cinematography
35mm rear-exterior cinema lens gliding gently closer to the open tailgate lounge, 24fps.

### F. Lighting
Deep cool twilight desert blue (6600K) contrasted against cozy 2800K warm cabin reading lamps.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 35mm rear tracking shot approaching the glowing open tailgate of `@PRODUCT_REFERENCE` overlooking vast desert dusk.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` leans back comfortably against quilted pillows holding a warm mug as twilight deepens peacefully.

### H. Audio
Whisper-quiet desert evening breeze and serene remote stillness with zero engine noise. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cluttered tangled gear, crooked tailgate, harsh neon interior strips, or distorted legs.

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
