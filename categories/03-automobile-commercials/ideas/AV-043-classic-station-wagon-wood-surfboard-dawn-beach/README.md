# AV-043: The Heritage Touring Wagon Surfboard Rack Dawn Beach

Category: Automobile and Vehicle Commercials
Subcategory: Heritage & Coastal Lifestyle
Concept ID: AV-043
Target Audience: Surfers, heritage car lovers, and coastal lifestyle viewers aged 22–50
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked on a misty coastal bluff at sunrise (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unbuckles a woven canvas roof strap on a cream-and-sage heritage wagon (`@PRODUCT_REFERENCE`) and slides a classic longboard cleanly off the aluminum rack.

## Creative Objective

Evoke timeless coastal surf-trip nostalgia and enduring station-wagon utility.

## Why This Concept Works

Heritage wagon + sunrise bluff + longboard unload hits an evergreen aspirational chord across generations.

## Visual Hook

At misty golden sunrise above rolling ocean swells, a surfer unstraps a single wooden-stringer longboard off a classic two-tone wagon roof.

## Required References

- `@PERSON_REFERENCE`: Surfer (`@PERSON_REFERENCE`) wearing a faded slate wetsuit half-down with a warm cream knit Baja hoodie.
- `@PRODUCT_REFERENCE`: Classic cream-and-sage two-tone heritage touring station wagon (`@PRODUCT_REFERENCE`) with brushed-aluminum roof rack carrying a single wooden-stringer longboard.
- `@LOCATION_REFERENCE`: Misty golden-sunrise coastal bluff dirt turnout (`@LOCATION_REFERENCE`) overlooking rolling ocean swells.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Surfer (`@PERSON_REFERENCE`) wearing a faded slate wetsuit half-down with a warm cream knit Baja hoodie)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty golden-sunrise coastal bluff dirt turnout (`@LOCATION_REFERENCE`) overlooking rolling ocean swells)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic cream-and-sage two-tone heritage touring station wagon (`@PRODUCT_REFERENCE`) with brushed-aluminum roof rack carrying a single wooden-stringer longboard)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` unclicks the woven canvas cam buckle securing the longboard atop `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides the longboard smoothly off the padded aluminum roof bars and tucks it comfortably under one arm.

## Main Production Prompt

### A. Video Objective
Evoke timeless coastal surf-trip nostalgia and enduring station-wagon utility.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Surfer (`@PERSON_REFERENCE`) wearing a faded slate wetsuit half-down with a warm cream knit Baja hoodie interacting naturally with Classic cream-and-sage two-tone heritage touring station wagon (`@PRODUCT_REFERENCE`) with brushed-aluminum roof rack carrying a single wooden-stringer longboard.

### D. Environment, Physical Geography & Prop Continuity
Misty golden-sunrise coastal bluff dirt turnout (`@LOCATION_REFERENCE`) overlooking rolling ocean swells. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens on gentle slow lateral slider, 24fps.

### F. Lighting
Warm golden ocean sunrise mist (4000K) wrapping softly around cream bodywork and wooden surfboard stringer.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` unclicks the woven canvas cam buckle securing the longboard atop `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides the longboard smoothly off the padded aluminum roof bars and tucks it comfortably under one arm.

### H. Audio
Crisp metal cam-buckle clink, padded rack slide whisper, and rolling distant ocean surf. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bent warped surfboard, extra roof racks, garbled license plates, or distorted hands.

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
