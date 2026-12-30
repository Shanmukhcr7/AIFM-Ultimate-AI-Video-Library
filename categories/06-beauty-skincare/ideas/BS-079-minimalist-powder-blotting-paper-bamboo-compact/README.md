# BS-079: The Unbleached Bamboo Oil-Blotting Paper Press

Category: Beauty and Skincare Advertisements
Subcategory: On-the-Go Touch-Up Beauty
Concept ID: BS-079
Target Audience: Combination/oily skin commuters aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit café table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls one whisper-thin unbleached bamboo blotting sheet from a sleek matte compact (`@PRODUCT_REFERENCE`) and presses it gently onto her T-zone for instant matte freshness.

## Creative Objective

Show zero-cakey shine control that preserves existing makeup.

## Why This Concept Works

Every commuter with midday shine loves clean blotting paper that never adds cakey powder buildup.

## Visual Hook

One whisper-thin unbleached bamboo blotting sheet lifts midday T-zone shine cleanly—leaving base makeup completely untouched.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a clean navy blazer in soft afternoon café light.
- `@PRODUCT_REFERENCE`: Slim matte-sand refillable bamboo-paper blotting compact (`@PRODUCT_REFERENCE`) pressed lightly onto a luminous nose bridge without disturbing makeup.
- `@LOCATION_REFERENCE`: Sunlit outdoor café marble table (`@LOCATION_REFERENCE`) in crisp afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a clean navy blazer in soft afternoon café light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor café marble table (`@LOCATION_REFERENCE`) in crisp afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slim matte-sand refillable bamboo-paper blotting compact (`@PRODUCT_REFERENCE`) pressed lightly onto a luminous nose bridge without disturbing makeup)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the slender unbleached sheet of `@PRODUCT_REFERENCE` gently onto her forehead and nose bridge.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the sheet cleanly away, revealing fresh soft-matte skin.

## Main Production Prompt

### A. Video Objective
Show zero-cakey shine control that preserves existing makeup.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a clean navy blazer in soft afternoon café light applying/demonstrating Slim matte-sand refillable bamboo-paper blotting compact (`@PRODUCT_REFERENCE`) pressed lightly onto a luminous nose bridge without disturbing makeup.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor café marble table (`@LOCATION_REFERENCE`) in crisp afternoon light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait close-up at nose-and-cheek height, 24fps.

### F. Lighting
Bright crisp afternoon café daylight (5000K) clearly showing shine reduction.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the slender unbleached sheet of `@PRODUCT_REFERENCE` gently onto her forehead and nose bridge.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the sheet cleanly away, revealing fresh soft-matte skin.

### H. Audio
Crisp delicate rice/bamboo paper rustle and quiet afternoon café ambiance. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid messy torn toilet paper, smudged foundation streaks, extra hands, or distorted nose.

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
