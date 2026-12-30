# FB-026: The Crisp Pastel Macaron Shell & Ganache Cross-Section

Category: Food and Beverage Commercials
Subcategory: Patisserie & Confections
Concept ID: FB-026
Target Audience: Pastry buyers and gifting shoppers aged 18–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit Parisian marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` breaks a delicate pastel-rose almond macaron (`@PRODUCT_REFERENCE`) gently in half, showcasing crisp eggshell crust and luscious ruby raspberry ganache.

## Creative Objective

Show authentic almond-meringue ruffled-feet texture and rich fruit ganache.

## Why This Concept Works

Clean macaron half-breaks in natural light show quality instantly without messy crumbs.

## Visual Hook

Macro close-up of fingertips breaking a delicate matte pastel-rose macaron cleanly in half—revealing ruffled feet and ruby ganache.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with clean natural nails wearing an ivory silk cuff.
- `@PRODUCT_REFERENCE`: Delicate matte pastel-rose French almond macaron (`@PRODUCT_REFERENCE`) with crisp ruffled feet and thick ruby raspberry-rose ganache filling.
- `@LOCATION_REFERENCE`: Sunlit Parisian patisserie marble café table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with clean natural nails wearing an ivory silk cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Parisian patisserie marble café table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Delicate matte pastel-rose French almond macaron (`@PRODUCT_REFERENCE`) with crisp ruffled feet and thick ruby raspberry-rose ganache filling)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up framing the smooth pastel-rose dome and ruffled feet of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` breaks `@PRODUCT_REFERENCE` cleanly in half revealing luscious ruby ganache.

## Main Production Prompt

### A. Video Objective
Show authentic almond-meringue ruffled-feet texture and rich fruit ganache.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with clean natural nails wearing an ivory silk cuff preparing/serving Delicate matte pastel-rose French almond macaron (`@PRODUCT_REFERENCE`) with crisp ruffled feet and thick ruby raspberry-rose ganache filling.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Parisian patisserie marble café table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on the macaron, 24fps.

### F. Lighting
Warm crisp morning sunlight (4800K) grazing smooth matte pastel-rose almond shells.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up framing the smooth pastel-rose dome and ruffled feet of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` breaks `@PRODUCT_REFERENCE` cleanly in half revealing luscious ruby ganache.

### H. Audio
Delicate crisp almond-meringue eggshell crunch and quiet morning café stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cracked hollow dry cookie, neon fluorescent pink dye, extra fingers, or blurred focus.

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
- **Duration:** 8 seconds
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
