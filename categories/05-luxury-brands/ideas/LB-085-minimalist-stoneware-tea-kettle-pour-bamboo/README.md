# LB-085: The Cast-Iron Tetsubin Kettle Hinoki Tea Pour

Category: Luxury Brand Commercials
Subcategory: Artisanal Tea & Heritage
Concept ID: LB-085
Target Audience: Tea collectors and minimalist design patrons aged 26–62
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit hinoki tea counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts a textured black Nambu cast-iron tetsubin (`@PRODUCT_REFERENCE`) smoothly and pours steaming hot water cleanly into a pale celadon kyusu teapot.

## Creative Objective

Show tactile contrast between pebbled black cast iron and smooth jade-pale celadon glaze.

## Why This Concept Works

Nambu cast iron + pale celadon + soft shoji light creates effortless wabi-sabi luxury.

## Visual Hook

Textured matte-black cast iron pours a glassy steaming arc into pale celadon porcelain beneath diffused shoji morning light.

## Required References

- `@PERSON_REFERENCE`: Host's hand (`@PERSON_REFERENCE`) wearing a clean rolled natural-dyed indigo linen cuff.
- `@PRODUCT_REFERENCE`: Hand-cast textured black Nambu Tekki iron tetsubin kettle (`@PRODUCT_REFERENCE`) pouring steaming clear water into a pale celadon porcelain kyusu teapot.
- `@LOCATION_REFERENCE`: Quiet sunlit Japanese hinoki-wood tea counter (`@LOCATION_REFERENCE`) with soft shoji screen morning glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hand (`@PERSON_REFERENCE`) wearing a clean rolled natural-dyed indigo linen cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit Japanese hinoki-wood tea counter (`@LOCATION_REFERENCE`) with soft shoji screen morning glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-cast textured black Nambu Tekki iron tetsubin kettle (`@PRODUCT_REFERENCE`) pouring steaming clear water into a pale celadon porcelain kyusu teapot)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` smoothly above the pale celadon kyusu teapot.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a clean steaming water arc fills the celadon pot gently as soft white steam curls upward.

## Main Production Prompt

### A. Video Objective
Show tactile contrast between pebbled black cast iron and smooth jade-pale celadon glaze.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Host's hand (`@PERSON_REFERENCE`) wearing a clean rolled natural-dyed indigo linen cuff interacting gracefully with Hand-cast textured black Nambu Tekki iron tetsubin kettle (`@PRODUCT_REFERENCE`) pouring steaming clear water into a pale celadon porcelain kyusu teapot.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit Japanese hinoki-wood tea counter (`@LOCATION_REFERENCE`) with soft shoji screen morning glow. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at teapot height, 24fps, crisp rising steam focus.

### F. Lighting
Soft diffused shoji-screen morning sunlight (5000K) backlighting delicate rising steam curls.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` smoothly above the pale celadon kyusu teapot.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a clean steaming water arc fills the celadon pot gently as soft white steam curls upward.

### H. Audio
Crisp quiet hot water pour stream, gentle cast-iron handle settle, and serene shoji room stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic electric kettle, messy splashed water, garbled tea stamps, or distorted fingers.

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
