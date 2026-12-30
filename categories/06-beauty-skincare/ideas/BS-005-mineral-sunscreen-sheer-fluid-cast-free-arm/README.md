# BS-005: The Zero-White-Cast Sheer Mineral SPF Glide

Category: Beauty and Skincare Advertisements
Subcategory: Sun Protection & SPF
Concept ID: BS-005
Target Audience: Everyday SPF buyers across all skin tones aged 18–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Sitting in bright morning sunlight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` blends two fluid stripes of sheer mineral SPF 50 (`@PRODUCT_REFERENCE`) smoothly across her forearm, revealing a natural satin-dewy finish with zero white cast.

## Creative Objective

Prove true invisible zero-white-cast mineral SPF performance on deeper skin tones.

## Why This Concept Works

White-cast tests on rich medium-deep skin are the #1 buyer decision-maker for mineral sunscreens.

## Visual Hook

Two generous stripes of fluid mineral SPF blend effortlessly onto rich warm brown skin—vanishing completely with zero chalky white cast.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with rich warm medium-deep brown skin tone and natural skin texture.
- `@PRODUCT_REFERENCE`: Weightless sheer fluid mineral SPF 50 lotion (`@PRODUCT_REFERENCE`) applied in two clean stripes along the forearm and blended completely clear.
- `@LOCATION_REFERENCE`: Sunlit outdoor stone terrace (`@LOCATION_REFERENCE`) in bright crisp morning sunlight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with rich warm medium-deep brown skin tone and natural skin texture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor stone terrace (`@LOCATION_REFERENCE`) in bright crisp morning sunlight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Weightless sheer fluid mineral SPF 50 lotion (`@PRODUCT_REFERENCE`) applied in two clean stripes along the forearm and blended completely clear)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` sweeps fingertips smoothly over two fluid stripes of `@PRODUCT_REFERENCE` on her forearm.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` absorbs completely clear into warm radiant skin with zero chalky residue.

## Main Production Prompt

### A. Video Objective
Prove true invisible zero-white-cast mineral SPF performance on deeper skin tones.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with rich warm medium-deep brown skin tone and natural skin texture applying/demonstrating Weightless sheer fluid mineral SPF 50 lotion (`@PRODUCT_REFERENCE`) applied in two clean stripes along the forearm and blended completely clear.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor stone terrace (`@LOCATION_REFERENCE`) in bright crisp morning sunlight. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime tracking the forearm blend in direct sun, 24fps.

### F. Lighting
Bright natural morning sunlight (5100K) showing honest real skin tone and satin finish.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` sweeps fingertips smoothly over two fluid stripes of `@PRODUCT_REFERENCE` on her forearm.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` absorbs completely clear into warm radiant skin with zero chalky residue.

### H. Audio
Soft smooth lotion glide on skin and quiet bright morning terrace birdsong. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid chalky purple-grey smear, shiny oil slick, garbled tube text, or distorted fingers.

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
