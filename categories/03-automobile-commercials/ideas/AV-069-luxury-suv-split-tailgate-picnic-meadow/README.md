# AV-069: The Luxury SUV Split-Tailgate Sunset Meadow Seat

Category: Automobile and Vehicle Commercials
Subcategory: Luxury SUVs & Lifestyle
Concept ID: AV-069
Target Audience: Country-weekend families and luxury SUV buyers aged 32–62
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked atop a golden-hour wildflower hill (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sit relaxed side-by-side on the leather-cushioned split lower tailgate of a deep-olive luxury SUV (`@PRODUCT_REFERENCE`) pouring warm tea from a thermos.

## Creative Objective

Sell iconic split-tailgate countryside hospitality and unhurried weekend luxury.

## Why This Concept Works

The split-tailgate meadow bench is an evergreen luxury SUV signature that feels warm and aspirational.

## Visual Hook

A power lower tailgate folds level into a tan-leather countryside bench overlooking golden sunset hills.

## Required References

- `@PERSON_REFERENCE`: Couple (`@PERSON_REFERENCE`) wearing clean cashmere sweaters in camel and oatmeal.
- `@PRODUCT_REFERENCE`: Heritage deep-olive luxury flagship SUV (`@PRODUCT_REFERENCE`) with power-folding split lower tailgate upholstered with tailored tan leather event cushions.
- `@LOCATION_REFERENCE`: Rolling golden-hour wildflower hillside meadow (`@LOCATION_REFERENCE`) overlooking misty green valley hills.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Couple (`@PERSON_REFERENCE`) wearing clean cashmere sweaters in camel and oatmeal)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rolling golden-hour wildflower hillside meadow (`@LOCATION_REFERENCE`) overlooking misty green valley hills)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heritage deep-olive luxury flagship SUV (`@PRODUCT_REFERENCE`) with power-folding split lower tailgate upholstered with tailored tan leather event cushions)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm lateral shot as the lower tailgate of `@PRODUCT_REFERENCE` settles level and `@PERSON_REFERENCE` sit comfortably side-by-side facing the golden valley.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours warm tea smoothly into an enamel cup as golden valley breeze sways tall grasses.

## Main Production Prompt

### A. Video Objective
Sell iconic split-tailgate countryside hospitality and unhurried weekend luxury.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Couple (`@PERSON_REFERENCE`) wearing clean cashmere sweaters in camel and oatmeal interacting naturally with Heritage deep-olive luxury flagship SUV (`@PRODUCT_REFERENCE`) with power-folding split lower tailgate upholstered with tailored tan leather event cushions.

### D. Environment, Physical Geography & Prop Continuity
Rolling golden-hour wildflower hillside meadow (`@LOCATION_REFERENCE`) overlooking misty green valley hills. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on gentle slow lateral slider behind and beside the tailgate, 24fps.

### F. Lighting
Warm 3900K golden-hour hillside sunbeams grazing wildflower tips and tan leather cushions.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm lateral shot as the lower tailgate of `@PRODUCT_REFERENCE` settles level and `@PERSON_REFERENCE` sit comfortably side-by-side facing the golden valley.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours warm tea smoothly into an enamel cup as golden valley breeze sways tall grasses.

### H. Audio
Gentle hillside breeze through tall grass, crisp thermos tea pour, and peaceful evening birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked collapsing tailgate, extra legs, garbled thermos labels, or artificial lens flare.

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
