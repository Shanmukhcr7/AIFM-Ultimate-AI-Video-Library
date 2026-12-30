# BS-053: The Peppermint & Birch Scalp Refresh Mist Part

Category: Beauty and Skincare Advertisements
Subcategory: Scalp Wellness & Refresh
Concept ID: BS-053
Target Audience: Active gym-goers and scalp-care buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

After morning movement (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` mists a pinpoint peppermint-and-birch cooling scalp tonic (`@PRODUCT_REFERENCE`) cleanly along her center hair part and massages lightly with fingertips for instant root lift.

## Creative Objective

Show clean non-chalky scalp refreshment between washes.

## Why This Concept Works

Point-and-mist scalp tonics are rapidly replacing white chalky aerosol dry shampoos.

## Visual Hook

A pinpoint-nozzle cooling scalp tonic mists lightly along a clean hair part—reviving root volume with zero wet grease.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a clean heather-grey athletic pullover with hair parted neatly.
- `@PRODUCT_REFERENCE`: Pinpoint-nozzle frosted glass peppermint-and-birch cooling scalp tonic (`@PRODUCT_REFERENCE`) misted lightly along a clean center hair part.
- `@LOCATION_REFERENCE`: Bright sunlit apartment mirror (`@LOCATION_REFERENCE`) after a morning workout.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a clean heather-grey athletic pullover with hair parted neatly)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit apartment mirror (`@LOCATION_REFERENCE`) after a morning workout)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pinpoint-nozzle frosted glass peppermint-and-birch cooling scalp tonic (`@PRODUCT_REFERENCE`) misted lightly along a clean center hair part)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` aims the pinpoint mist nozzle of `@PRODUCT_REFERENCE` cleanly along her parted hairline.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` massages fingertips gently at the roots, lifting airy volume cleanly.

## Main Production Prompt

### A. Video Objective
Show clean non-chalky scalp refreshment between washes.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a clean heather-grey athletic pullover with hair parted neatly applying/demonstrating Pinpoint-nozzle frosted glass peppermint-and-birch cooling scalp tonic (`@PRODUCT_REFERENCE`) misted lightly along a clean center hair part.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit apartment mirror (`@LOCATION_REFERENCE`) after a morning workout. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait close-up at crown part-line height, 24fps.

### F. Lighting
Bright crisp morning daylight (5100K) catching clean parted roots and fine mist.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` aims the pinpoint mist nozzle of `@PRODUCT_REFERENCE` cleanly along her parted hairline.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` massages fingertips gently at the roots, lifting airy volume cleanly.

### H. Audio
Crisp pinpoint micro-mist spritz, soft fingertip root-massage brush, and quiet room tone. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid chalky white powder residue, soaking wet dripping hair, garbled bottle labels, or distorted fingers.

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
