# LB-093: The Carved Stone Courtyard Fountain Morning Ripple

Category: Luxury Brand Commercials
Subcategory: Estate Gardens & Architecture
Concept ID: LB-093
Target Audience: Landscape architects and Mediterranean estate buyers aged 30–65
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Shaded gently by ancient olive trees (`@LOCATION_REFERENCE`), a monolithic hand-carved limestone reflecting fountain (`@PRODUCT_REFERENCE`) ripples softly beneath a slim aged-bronze spout in warm morning light.

## Creative Objective

Show serene Mediterranean estate landscape architecture and acoustic water calm.

## Why This Concept Works

Soft morning sunlight + ancient olive trees + limestone fountain ripples create instant timeless peace.

## Visual Hook

A slim aged-bronze wall spout feeds calm concentric water rings across a monolithic carved limestone courtyard basin in morning sun.

## Required References

- `@PRODUCT_REFERENCE`: Low monolithic hand-carved limestone rectangular courtyard reflecting fountain (`@PRODUCT_REFERENCE`) with calm mirror surface fed by a slim bronze water spout.
- `@LOCATION_REFERENCE`: Sunlit Provençal stone estate courtyard (`@LOCATION_REFERENCE`) shaded by ancient silver-green olive trees.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Provençal stone estate courtyard (`@LOCATION_REFERENCE`) shaded by ancient silver-green olive trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Low monolithic hand-carved limestone rectangular courtyard reflecting fountain (`@PRODUCT_REFERENCE`) with calm mirror surface fed by a slim bronze water spout)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm glide along the mossy carved limestone rim toward the aged-bronze spout of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle sunlit ripples spread serenely across the dark limestone water mirror.

## Main Production Prompt

### A. Video Objective
Show serene Mediterranean estate landscape architecture and acoustic water calm.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Low monolithic hand-carved limestone rectangular courtyard reflecting fountain (`@PRODUCT_REFERENCE`) with calm mirror surface fed by a slim bronze water spout.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Provençal stone estate courtyard (`@LOCATION_REFERENCE`) shaded by ancient silver-green olive trees. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema slider gliding gently alongside the carved stone basin rim, 24fps.

### F. Lighting
Warm 4600K dappled morning sunbeams filtering through silver-green olive leaves onto water.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm glide along the mossy carved limestone rim toward the aged-bronze spout of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle sunlit ripples spread serenely across the dark limestone water mirror.

### H. Audio
Soothing soft bronze-spout water trickle and peaceful morning Provençal birdsong. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid gaudy multi-tier cherub fountain, bright blue dyed pool water, plastic hoses, or crooked stone.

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
