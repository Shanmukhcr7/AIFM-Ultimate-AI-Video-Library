# SE-088: The Brass-Weighted Wireless Mechanical Numpad Desk

Category: Smartphone and Electronics Advertisements
Subcategory: Desk Peripherals & Keyboards
Concept ID: SE-088
Target Audience: Finance pros, 3D modelers, and custom-keyboard collectors aged 22–48
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Sitting on a wool felt desk mat (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` types three crisp numeric taps on a forest-green wireless mechanical numpad (`@PRODUCT_REFERENCE`) and turns its top-right brass rotary knob smoothly.

## Creative Objective

Showcase custom-keyboard acoustics and precision brass hardware in a compact wireless companion.

## Why This Concept Works

Forest green anodizing paired with cream keycaps and brushed brass creates instant visual and auditory desire.

## Visual Hook

Macro shot of a heavy brushed-brass encoder knob turning with crisp tactile clicks beside creamy matte keycaps.

## Required References

- `@PERSON_REFERENCE`: Designer's hand (`@PERSON_REFERENCE`) wearing a clean cream ribbed sweater cuff.
- `@PRODUCT_REFERENCE`: Compact CNC-anodized forest-green wireless mechanical numpad (`@PRODUCT_REFERENCE`) with brushed-brass rotary encoder knob and matte cream PBT keycaps.
- `@LOCATION_REFERENCE`: Warm walnut studio desk (`@LOCATION_REFERENCE`) beside a minimalist laptop and wool felt desk mat.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Designer's hand (`@PERSON_REFERENCE`) wearing a clean cream ribbed sweater cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut studio desk (`@LOCATION_REFERENCE`) beside a minimalist laptop and wool felt desk mat)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact CNC-anodized forest-green wireless mechanical numpad (`@PRODUCT_REFERENCE`) with brushed-brass rotary encoder knob and matte cream PBT keycaps)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` taps three crisp keys on `@PRODUCT_REFERENCE` with smooth natural finger motion.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` reaches up to the top-right brushed-brass rotary knob and turns it smoothly with crisp tactile detents.

## Main Production Prompt

### A. Video Objective
Showcase custom-keyboard acoustics and precision brass hardware in a compact wireless companion.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Designer's hand (`@PERSON_REFERENCE`) wearing a clean cream ribbed sweater cuff interacting naturally with Compact CNC-anodized forest-green wireless mechanical numpad (`@PRODUCT_REFERENCE`) with brushed-brass rotary encoder knob and matte cream PBT keycaps.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut studio desk (`@LOCATION_REFERENCE`) beside a minimalist laptop and wool felt desk mat. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 45-degree desk angle, 24fps, crisp focus on brass knob and keycaps.

### F. Lighting
Soft warm afternoon window light (4800K) catching brushed brass chamfers and wool felt texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` taps three crisp keys on `@PRODUCT_REFERENCE` with smooth natural finger motion.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` reaches up to the top-right brushed-brass rotary knob and turns it smoothly with crisp tactile detents.

### H. Audio
Deep creamy mechanical switch thock foley followed by crisp metallic rotary encoder clicks. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled keycap legends, crooked brass knob, extra key rows, or distorted fingers.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
