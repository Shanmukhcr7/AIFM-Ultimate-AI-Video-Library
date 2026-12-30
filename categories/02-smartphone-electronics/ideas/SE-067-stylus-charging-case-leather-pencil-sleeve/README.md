# SE-067: The Anodized Stylus Travel Case Desk Unsnap

Category: Smartphone and Electronics Advertisements
Subcategory: Creative Peripherals
Concept ID: SE-067
Target Audience: Digital illustrators, students, and tablet travelers aged 18–40
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit café oak table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides open a slim brushed-aluminum stylus case (`@PRODUCT_REFERENCE`), lifts the digital pen cleanly, and sets the case beside their tablet.

## Creative Objective

Elevate stylus protection and spare-nib organization into a tactile luxury ritual.

## Why This Concept Works

Every artist has lost a stylus nib in a backpack; a sleek fountain-pen-style travel case fixes that elegantly.

## Visual Hook

A slim aluminum pill case slides open smoothly on a café table, presenting a digital stylus and spare nibs like a fountain-pen jewel box.

## Required References

- `@PERSON_REFERENCE`: Illustrator's hands (`@PERSON_REFERENCE`) wearing a soft charcoal knit sweater cuff.
- `@PRODUCT_REFERENCE`: Slim pill-shaped brushed-aluminum & matte-black stylus travel case (`@PRODUCT_REFERENCE`) holding a sleek digital pen and spare nibs inside.
- `@LOCATION_REFERENCE`: Sunlit café oak table (`@LOCATION_REFERENCE`) beside a matte-glass tablet and ceramic espresso cup.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Illustrator's hands (`@PERSON_REFERENCE`) wearing a soft charcoal knit sweater cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit café oak table (`@LOCATION_REFERENCE`) beside a matte-glass tablet and ceramic espresso cup)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slim pill-shaped brushed-aluminum & matte-black stylus travel case (`@PRODUCT_REFERENCE`) holding a sleek digital pen and spare nibs inside)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm close-up as `@PERSON_REFERENCE` slides the anodized cover of `@PRODUCT_REFERENCE` smoothly open across the oak table.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the digital stylus cleanly from its felt cradle while the spare nibs remain seated.

## Main Production Prompt

### A. Video Objective
Elevate stylus protection and spare-nib organization into a tactile luxury ritual.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Illustrator's hands (`@PERSON_REFERENCE`) wearing a soft charcoal knit sweater cuff interacting naturally with Slim pill-shaped brushed-aluminum & matte-black stylus travel case (`@PRODUCT_REFERENCE`) holding a sleek digital pen and spare nibs inside.

### D. Environment, Physical Geography & Prop Continuity
Sunlit café oak table (`@LOCATION_REFERENCE`) beside a matte-glass tablet and ceramic espresso cup. Fixed spatial positions throughout.

### E. Cinematography
50mm tabletop cinema slider at 24fps, crisp natural bokeh.

### F. Lighting
Warm morning café window light (4700K) catching brushed aluminum rails and oak grain.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm close-up as `@PERSON_REFERENCE` slides the anodized cover of `@PRODUCT_REFERENCE` smoothly open across the oak table.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the digital stylus cleanly from its felt cradle while the spare nibs remain seated.

### H. Audio
Silky anodized aluminum slide whisper, soft felt lift, and quiet morning café room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bent stylus shaft, loose bouncing spare nibs, extra pens appearing, or distorted fingers.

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
