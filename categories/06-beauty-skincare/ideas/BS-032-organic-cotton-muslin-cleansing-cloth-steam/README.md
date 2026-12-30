# BS-032: The Warm Steamed Muslin Cloth Facial Press

Category: Beauty and Skincare Advertisements
Subcategory: Spa Cleansing & Slow Beauty
Concept ID: BS-032
Target Audience: Slow-beauty & holistic skincare buyers aged 24–55
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In serene morning bathroom light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unfolds a warm steaming organic cotton muslin cloth (`@PRODUCT_REFERENCE`) and presses it gently across her cheeks with eyes calmly closed.

## Creative Objective

Sell unhurried hot-cloth cleansing ritual calm over rushed sink splashing.

## Why This Concept Works

Warm steaming muslin cloth presses evoke instant five-star facialist spa relaxation.

## Visual Hook

Soft morning steam rises from a folded organic cotton muslin cloth pressed gently over closed eyes and cheekbones.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with eyes peacefully closed wearing a clean white waffle robe.
- `@PRODUCT_REFERENCE`: Softly textured triple-weave organic unbleached-cotton muslin facial cloth (`@PRODUCT_REFERENCE`) emitting gentle warm spa steam.
- `@LOCATION_REFERENCE`: Serene sunlit minimalist bathroom (`@LOCATION_REFERENCE`) with warm morning rays.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with eyes peacefully closed wearing a clean white waffle robe)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Serene sunlit minimalist bathroom (`@LOCATION_REFERENCE`) with warm morning rays)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Softly textured triple-weave organic unbleached-cotton muslin facial cloth (`@PRODUCT_REFERENCE`) emitting gentle warm spa steam)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` lifts the steaming folded organic muslin cloth (`@PRODUCT_REFERENCE`) toward her face.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses the warm cloth gently over her cheeks and takes one calm slow breath.

## Main Production Prompt

### A. Video Objective
Sell unhurried hot-cloth cleansing ritual calm over rushed sink splashing.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with eyes peacefully closed wearing a clean white waffle robe applying/demonstrating Softly textured triple-weave organic unbleached-cotton muslin facial cloth (`@PRODUCT_REFERENCE`) emitting gentle warm spa steam.

### D. Environment, Physical Geography & Prop Continuity
Serene sunlit minimalist bathroom (`@LOCATION_REFERENCE`) with warm morning rays. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait cinema lens at face height, 24fps, crisp sunlit steam wisps.

### F. Lighting
Warm 4700K morning window sunbeams backlighting delicate warm steam rising from the cloth.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` lifts the steaming folded organic muslin cloth (`@PRODUCT_REFERENCE`) toward her face.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses the warm cloth gently over her cheeks and takes one calm slow breath.

### H. Audio
Soft damp organic cotton rustle, quiet calm exhale breath, and serene morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh synthetic microfiber rag, dripping messy water streams, extra hands, or distorted face.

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
- **Duration:** 10 seconds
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
