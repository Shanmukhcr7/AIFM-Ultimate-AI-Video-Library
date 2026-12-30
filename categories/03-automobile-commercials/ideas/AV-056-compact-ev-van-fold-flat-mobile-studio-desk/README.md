# AV-056: The Electric Camper Van Fold-Down Walnut Work Desk

Category: Automobile and Vehicle Commercials
Subcategory: Digital Nomad Vehicles
Concept ID: AV-056
Target Audience: Remote creatives, van-lifers, and mobile photographers aged 22–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit electric camper van parked above coastal cliffs (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unlatches a flush walnut fold-down desk (`@PRODUCT_REFERENCE`) and sets a closed aluminum laptop cleanly onto it.

## Creative Objective

Sell calm mobile-office freedom built directly into clean electric van architecture.

## Why This Concept Works

Turning a sleek van interior into a coastal corner office in two seconds resonates deeply with remote workers.

## Visual Hook

Fingertips unlatch a flush walnut wall panel inside an electric van—dropping a sunlit mobile studio desk overlooking misty coastal cliffs.

## Required References

- `@PERSON_REFERENCE`: Remote designer (`@PERSON_REFERENCE`) wearing a soft oatmeal knit sweater.
- `@PRODUCT_REFERENCE`: Warm walnut fold-down interior mobile workstation table (`@PRODUCT_REFERENCE`) mounted inside a sunlit cream-paneled electric camper van.
- `@LOCATION_REFERENCE`: Open rear van overlook facing misty green coastal cliffs at morning (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Remote designer (`@PERSON_REFERENCE`) wearing a soft oatmeal knit sweater)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Open rear van overlook facing misty green coastal cliffs at morning (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm walnut fold-down interior mobile workstation table (`@PRODUCT_REFERENCE`) mounted inside a sunlit cream-paneled electric camper van)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Interior 35mm shot as `@PERSON_REFERENCE` turns the brass latch and folds `@PRODUCT_REFERENCE` smoothly downward into horizontal lock.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests their slim aluminum laptop cleanly onto the walnut table facing the misty ocean cliffs.

## Main Production Prompt

### A. Video Objective
Sell calm mobile-office freedom built directly into clean electric van architecture.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Remote designer (`@PERSON_REFERENCE`) wearing a soft oatmeal knit sweater interacting naturally with Warm walnut fold-down interior mobile workstation table (`@PRODUCT_REFERENCE`) mounted inside a sunlit cream-paneled electric camper van.

### D. Environment, Physical Geography & Prop Continuity
Open rear van overlook facing misty green coastal cliffs at morning (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
35mm interior cinema lens looking smoothly past the desk toward misty cliffs, 24fps.

### F. Lighting
Soft morning coastal daylight (5200K) streaming through the open rear doors across warm walnut grain.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Interior 35mm shot as `@PERSON_REFERENCE` turns the brass latch and folds `@PRODUCT_REFERENCE` smoothly downward into horizontal lock.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests their slim aluminum laptop cleanly onto the walnut table facing the misty ocean cliffs.

### H. Audio
Crisp brass latch click, soft damped hinge lock, and distant gentle ocean surf breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbling slanted table, garbled laptop screen UI, messy tangled cords, or distorted hands.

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
