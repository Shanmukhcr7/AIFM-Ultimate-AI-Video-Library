# SE-098: The Pocket Balanced DAC/Amp Leather-Sleeve Audio Ritual

Category: Smartphone and Electronics Advertisements
Subcategory: Hi-Fi & Portable Audio
Concept ID: SE-098
Target Audience: Portable audiophiles, IEM collectors, and commuters aged 20–45
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit train window table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` clicks a braided headphone jack into a leather-wrapped portable DAC/amp (`@PRODUCT_REFERENCE`) beside a dark-screened smartphone and rolls the knurled brass wheel.

## Creative Objective

Show effortless studio-grade Hi-Fi listening on the move.

## Why This Concept Works

Leather-wrapped gunmetal beside sunlit train scenery turns portable audio into pure travel romance.

## Visual Hook

Fingertips plug a braided 4.4mm balanced headphone jack into a leather-clad pocket DAC/amp while countryside blurs softly past the train window.

## Required References

- `@PERSON_REFERENCE`: Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy wool coat cuff.
- `@PRODUCT_REFERENCE`: Matchbox-sized brushed-gunmetal portable USB-C DAC/amp (`@PRODUCT_REFERENCE`) wrapped in a stitched espresso leather sleeve with knurled volume wheel.
- `@LOCATION_REFERENCE`: Quiet sunlit window seat table aboard a modern intercity train (`@LOCATION_REFERENCE`) with soft green countryside gliding past outside.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy wool coat cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit window seat table aboard a modern intercity train (`@LOCATION_REFERENCE`) with soft green countryside gliding past outside)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matchbox-sized brushed-gunmetal portable USB-C DAC/amp (`@PRODUCT_REFERENCE`) wrapped in a stitched espresso leather sleeve with knurled volume wheel)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` seats the braided 4.4mm plug cleanly into the end of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rolls the tiny knurled side wheel smoothly as calm green countryside glides past outside.

## Main Production Prompt

### A. Video Objective
Show effortless studio-grade Hi-Fi listening on the move.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy wool coat cuff interacting naturally with Matchbox-sized brushed-gunmetal portable USB-C DAC/amp (`@PRODUCT_REFERENCE`) wrapped in a stitched espresso leather sleeve with knurled volume wheel.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit window seat table aboard a modern intercity train (`@LOCATION_REFERENCE`) with soft green countryside gliding past outside. Fixed spatial positions throughout.

### E. Cinematography
50mm tabletop cinema lens at 24fps, soft sunlit countryside motion outside glass.

### F. Lighting
Warm afternoon window sunlight (4800K) grazing stitched espresso leather and brushed gunmetal.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` seats the braided 4.4mm plug cleanly into the end of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rolls the tiny knurled side wheel smoothly as calm green countryside glides past outside.

### H. Audio
Crisp gold-plated jack snap, soft leather sleeve creak, and gentle rhythmic intercity train hum. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid extra headphone jacks, tangled knots of wires, garbled phone UI, or distorted fingers.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
