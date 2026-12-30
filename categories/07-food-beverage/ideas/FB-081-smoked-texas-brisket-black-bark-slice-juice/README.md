# FB-081: The 14-Hour Smoked Brisket Bark Slice & Juice Press

Category: Food and Beverage Commercials
Subcategory: BBQ & Slow-Smoked Grill
Concept ID: FB-081
Target Audience: BBQ lovers and smokehouse diners aged 20–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a butcher-paper cutting block (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slices effortlessly through 14-hour smoked brisket (`@PRODUCT_REFERENCE`), exposing tender marbled meat and pink smoke ring.

## Creative Objective

Show tender melt-in-hand slice resistance and natural smoky bark texture.

## Why This Concept Works

Slow clean brisket slicing reveals tenderness better than any voiceover.

## Visual Hook

A long slicing blade glides effortlessly through peppery mahogany bark—revealing a pink smoke ring and glistening juices.

## Required References

- `@PERSON_REFERENCE`: Pitmaster's gloved hand (`@PERSON_REFERENCE`) wearing black nitrile gloves holding a long slicing knife.
- `@PRODUCT_REFERENCE`: Peppery mahogany-black bark smoked beef brisket (`@PRODUCT_REFERENCE`) showing a crisp pink smoke ring and glistening natural juices.
- `@LOCATION_REFERENCE`: Butcher-paper-lined oak smokehouse cutting block (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pitmaster's gloved hand (`@PERSON_REFERENCE`) wearing black nitrile gloves holding a long slicing knife)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Butcher-paper-lined oak smokehouse cutting block (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Peppery mahogany-black bark smoked beef brisket (`@PRODUCT_REFERENCE`) showing a crisp pink smoke ring and glistening natural juices)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as long slicing blade glides cleanly through peppery bark of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the fresh slice folds softly open, revealing rosy smoke ring and glistening juices.

## Main Production Prompt

### A. Video Objective
Show tender melt-in-hand slice resistance and natural smoky bark texture.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Pitmaster's gloved hand (`@PERSON_REFERENCE`) wearing black nitrile gloves holding a long slicing knife preparing/serving Peppery mahogany-black bark smoked beef brisket (`@PRODUCT_REFERENCE`) showing a crisp pink smoke ring and glistening natural juices.

### D. Environment, Physical Geography & Prop Continuity
Butcher-paper-lined oak smokehouse cutting block (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm prime at cutting board height, 24fps.

### F. Lighting
Warm 3900K smokehouse side light gleaming across glistening beef juices.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as long slicing blade glides cleanly through peppery bark of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the fresh slice folds softly open, revealing rosy smoke ring and glistening juices.

### H. Audio
Crisp pepper-bark knife whisper and quiet smokehouse ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry gray stringy beef, excessive violent squeezing wasting juice, messy splatters, or distorted fingers.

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

- **Formula:** `[CHARACTER/DISH SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking appetizing food texture, crust/liquid viscosity, and tableware geometry before video generation prevents morphing artifacts.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked macro tripod or smooth tabletop slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the food/character and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal menu variations for instant visual consistency.
- Add menu typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form culinary ASMR & specialty food commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
