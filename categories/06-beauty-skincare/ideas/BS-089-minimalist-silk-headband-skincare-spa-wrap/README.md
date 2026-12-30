# BS-089: The Plush Organic Cotton Spa Headband Morning Prep

Category: Beauty and Skincare Advertisements
Subcategory: Skincare Tools & Prep
Concept ID: BS-089
Target Audience: Skincare routine creators and spa buyers aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing before a sunlit bathroom mirror (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sweeps her loose hair smoothly back with a plush wide organic cotton spa headband (`@PRODUCT_REFERENCE`) ready to cleanse.

## Creative Objective

Show practical, aesthetic 'GRWM' morning routine prep.

## Why This Concept Works

Every skincare creator begins Reels by sweeping hair back—aesthetic organic terry headbands sell effortlessly.

## Visual Hook

Two seconds to zero wet bangs—wrap a cloud-soft organic terry spa headband smoothly back to start your morning skincare routine.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with fresh bare morning skin wearing a clean cream robe.
- `@PRODUCT_REFERENCE`: Plush wide organic unbleached terry-cotton spa skincare headband (`@PRODUCT_REFERENCE`) with neat hook-and-loop closure holding hair cleanly back.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with fresh bare morning skin wearing a clean cream robe)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Plush wide organic unbleached terry-cotton spa skincare headband (`@PRODUCT_REFERENCE`) with neat hook-and-loop closure holding hair cleanly back)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Clean 50mm portrait shot as `@PERSON_REFERENCE` positions `@PRODUCT_REFERENCE` gently across her forehead.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides `@PRODUCT_REFERENCE` smoothly back along her hairline, framing fresh morning skin cleanly.

## Main Production Prompt

### A. Video Objective
Show practical, aesthetic 'GRWM' morning routine prep.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with fresh bare morning skin wearing a clean cream robe applying/demonstrating Plush wide organic unbleached terry-cotton spa skincare headband (`@PRODUCT_REFERENCE`) with neat hook-and-loop closure holding hair cleanly back.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at face height, 24fps.

### F. Lighting
Bright crisp morning window light (5000K) catching plush organic terry texture.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Clean 50mm portrait shot as `@PERSON_REFERENCE` positions `@PRODUCT_REFERENCE` gently across her forehead.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides `@PRODUCT_REFERENCE` smoothly back along her hairline, framing fresh morning skin cleanly.

### H. Audio
Soft plush cotton terry brush and quiet morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant goofy novelty bunny ears headband, messy stray wet hairs in eyes, extra hands, or distorted face.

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
