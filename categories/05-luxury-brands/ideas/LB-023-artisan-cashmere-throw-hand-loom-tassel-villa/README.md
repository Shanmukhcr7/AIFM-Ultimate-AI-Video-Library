# LB-023: The Double-Faced Camel Cashmere Throw Villa Sofa

Category: Luxury Brand Commercials
Subcategory: Home Couture & Textiles
Concept ID: LB-023
Target Audience: Luxury home-decor buyers and seasonal gifters aged 28–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit limestone living room (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unfolds a sumptuous double-faced camel-and-ivory cashmere throw (`@PRODUCT_REFERENCE`) and drapes it gracefully over a crisp white linen sofa arm.

## Creative Objective

Show tactile plushness and effortless interior styling warmth.

## Why This Concept Works

Draping a double-faced camel-and-ivory throw over white linen creates instant editorial warmth.

## Visual Hook

Fingertips drape a cloud-soft double-faced camel-and-ivory cashmere throw effortlessly over a crisp white linen sofa arm.

## Required References

- `@PERSON_REFERENCE`: Stylist's hands (`@PERSON_REFERENCE`) wearing a clean cream linen sleeve.
- `@PRODUCT_REFERENCE`: Sumptuous double-faced camel-and-ivory pure cashmere throw blanket (`@PRODUCT_REFERENCE`) with thick hand-twisted fringes.
- `@LOCATION_REFERENCE`: Sunlit minimalist linen sofa inside a limestone architectural living room (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Stylist's hands (`@PERSON_REFERENCE`) wearing a clean cream linen sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist linen sofa inside a limestone architectural living room (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sumptuous double-faced camel-and-ivory pure cashmere throw blanket (`@PRODUCT_REFERENCE`) with thick hand-twisted fringes)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` sweeps `@PRODUCT_REFERENCE` smoothly across the crisp white linen sofa arm.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` adjusts the ivory reverse fold lightly, letting the thick twisted fringes settle softly.

## Main Production Prompt

### A. Video Objective
Show tactile plushness and effortless interior styling warmth.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Stylist's hands (`@PERSON_REFERENCE`) wearing a clean cream linen sleeve interacting gracefully with Sumptuous double-faced camel-and-ivory pure cashmere throw blanket (`@PRODUCT_REFERENCE`) with thick hand-twisted fringes.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist linen sofa inside a limestone architectural living room (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at sofa-arm height, 24fps, smooth slight pull-back.

### F. Lighting
Warm crisp afternoon window sunlight (4800K) grazing fuzzy cashmere nap and twisted fringes.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` sweeps `@PRODUCT_REFERENCE` smoothly across the crisp white linen sofa arm.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` adjusts the ivory reverse fold lightly, letting the thick twisted fringes settle softly.

### H. Audio
Whisper-soft plush cashmere brush and quiet sunlit living-room ambiance. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thin shiny polyester fleece blanket, tangled uneven fringes, garbled sewn tags, or distorted hands.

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
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
