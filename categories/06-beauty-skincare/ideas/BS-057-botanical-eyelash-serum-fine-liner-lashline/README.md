# BS-057: The Peptide Lash-Enhancing Serum Night Sweep

Category: Beauty and Skincare Advertisements
Subcategory: Targeted Lash & Eye Care
Concept ID: BS-057
Target Audience: Clean-beauty & lash-care shoppers aged 20–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In calm evening vanity light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` closes her eye gently and glides a hair-thin peptide lash serum brush (`@PRODUCT_REFERENCE`) once cleanly along her upper lash root.

## Creative Objective

Demonstrate safe, gentle one-swipe precision application.

## Why This Concept Works

Clear close-up demonstration reassures buyers the serum won't drip into eyes.

## Visual Hook

Extreme macro of a hair-thin brush tip laying one weightless clear peptide sweep cleanly along the bare upper lash line.

## Required References

- `@PERSON_REFERENCE`: Woman's upper eye (`@PERSON_REFERENCE`) with clean bare skin in soft evening light.
- `@PRODUCT_REFERENCE`: Ultra-fine pointed brush applicator (`@PRODUCT_REFERENCE`) gliding clear botanical peptide lash serum cleanly along the upper lash root.
- `@LOCATION_REFERENCE`: Quiet evening bathroom vanity mirror (`@LOCATION_REFERENCE`) in soft warm lamp light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman's upper eye (`@PERSON_REFERENCE`) with clean bare skin in soft evening light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet evening bathroom vanity mirror (`@LOCATION_REFERENCE`) in soft warm lamp light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-fine pointed brush applicator (`@PRODUCT_REFERENCE`) gliding clear botanical peptide lash serum cleanly along the upper lash root)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` holds the fine pointed tip of `@PRODUCT_REFERENCE` poised at the inner upper lash corner.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the fine brush glides in one steady, clean sweep along the bare upper lash line.

## Main Production Prompt

### A. Video Objective
Demonstrate safe, gentle one-swipe precision application.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman's upper eye (`@PERSON_REFERENCE`) with clean bare skin in soft evening light applying/demonstrating Ultra-fine pointed brush applicator (`@PRODUCT_REFERENCE`) gliding clear botanical peptide lash serum cleanly along the upper lash root.

### D. Environment, Physical Geography & Prop Continuity
Quiet evening bathroom vanity mirror (`@LOCATION_REFERENCE`) in soft warm lamp light. Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on the closed upper eyelid, 24fps.

### F. Lighting
Warm 3400K evening vanity light catching fine natural lashes and clear serum gleam.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` holds the fine pointed tip of `@PRODUCT_REFERENCE` poised at the inner upper lash corner.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the fine brush glides in one steady, clean sweep along the bare upper lash line.

### H. Audio
Serene quiet evening bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid poking inside open eyeball, dripping messy liquid, heavy eyeliner makeup, or distorted eyelid.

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

- **Formula:** `[CHARACTER/PRODUCT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking natural skin texture, pore detail, and packaging geometry before video generation prevents plastic skin smoothing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth precision slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/product and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form clean-beauty & skincare commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
