# LB-018: The Limoges Porcelain & 24k Gold-Rim Tea Pour

Category: Luxury Brand Commercials
Subcategory: Fine Porcelain & Tableware
Concept ID: LB-018
Target Audience: Fine tableware collectors and luxury hospitality buyers aged 28–65
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit salon marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tilts a paper-thin gold-rimmed Limoges teapot (`@PRODUCT_REFERENCE`) smoothly, pouring steaming amber tea into a matching translucent porcelain cup.

## Creative Objective

Show bone-china/Limoges translucency and hand-burnished 24k gold rim craft.

## Why This Concept Works

Golden tea pouring into paper-thin glowing porcelain in morning lace shadows is timeless salon elegance.

## Visual Hook

Luminous morning light shines straight through paper-thin translucent Limoges porcelain as amber Darjeeling tea pours silently.

## Required References

- `@PERSON_REFERENCE`: Host's hand (`@PERSON_REFERENCE`) wearing a tailored ivory silk sleeve cuff.
- `@PRODUCT_REFERENCE`: Paper-thin translucent white Limoges porcelain teapot and saucer cup (`@PRODUCT_REFERENCE`) delicately hand-rimmed in burnished 24k matte gold.
- `@LOCATION_REFERENCE`: Sunlit Parisian salon herringbone parquet & marble side table (`@LOCATION_REFERENCE`) with soft morning lace curtain shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hand (`@PERSON_REFERENCE`) wearing a tailored ivory silk sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Parisian salon herringbone parquet & marble side table (`@LOCATION_REFERENCE`) with soft morning lace curtain shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Paper-thin translucent white Limoges porcelain teapot and saucer cup (`@PRODUCT_REFERENCE`) delicately hand-rimmed in burnished 24k matte gold)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` smoothly above the gold-rimmed saucer cup.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a glassy amber tea arc fills the translucent cup gently as delicate white steam curls upward.

## Main Production Prompt

### A. Video Objective
Show bone-china/Limoges translucency and hand-burnished 24k gold rim craft.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Host's hand (`@PERSON_REFERENCE`) wearing a tailored ivory silk sleeve cuff interacting gracefully with Paper-thin translucent white Limoges porcelain teapot and saucer cup (`@PRODUCT_REFERENCE`) delicately hand-rimmed in burnished 24k matte gold.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Parisian salon herringbone parquet & marble side table (`@LOCATION_REFERENCE`) with soft morning lace curtain shadows. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at teacup height, 24fps, crisp rising steam focus.

### F. Lighting
Warm 4600K morning window backlight illuminating translucent porcelain walls and rising steam.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` smoothly above the gold-rimmed saucer cup.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a glassy amber tea arc fills the translucent cup gently as delicate white steam curls upward.

### H. Audio
Delicate quiet tea pour stream, soft porcelain lid steady tap, and serene morning salon stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick clunky ceramic diner mug, garbled bottom stamps, messy spilled tea, or distorted fingers.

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
