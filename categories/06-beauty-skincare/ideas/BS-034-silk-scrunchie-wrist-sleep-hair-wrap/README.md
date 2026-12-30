# BS-034: The 22-Momme Champagne Silk Scrunchie Ponytail

Category: Beauty and Skincare Advertisements
Subcategory: Hair Accessories & Protection
Concept ID: BS-034
Target Audience: Haircare & clean-beauty shoppers aged 16–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside a sunlit bedroom window (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` gathers her glossy hair into a loose low ponytail and wraps a plush champagne mulberry silk scrunchie (`@PRODUCT_REFERENCE`) smoothly around twice.

## Creative Objective

Showcase crease-free, snag-free mulberry silk hair protection.

## Why This Concept Works

Soft champagne silk scrunchies catching morning hair light feel effortlessly wearable.

## Visual Hook

Fingertips slide a plush champagne silk scrunchie smoothly into glossy waves—zero elastic snag or breakage.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) seen from three-quarter back wearing a soft ivory ribbed tee.
- `@PRODUCT_REFERENCE`: Plush oversized 22-momme champagne-blush mulberry silk scrunchie (`@PRODUCT_REFERENCE`) looped gently around glossy waves.
- `@LOCATION_REFERENCE`: Sunlit bedroom window corner (`@LOCATION_REFERENCE`) in warm morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) seen from three-quarter back wearing a soft ivory ribbed tee)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit bedroom window corner (`@LOCATION_REFERENCE`) in warm morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Plush oversized 22-momme champagne-blush mulberry silk scrunchie (`@PRODUCT_REFERENCE`) looped gently around glossy waves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Clean 50mm rear-three-quarter shot as `@PERSON_REFERENCE` gathers glossy hair into a loose low ponytail.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` wraps `@PRODUCT_REFERENCE` smoothly around twice, letting lush waves fan softly.

## Main Production Prompt

### A. Video Objective
Showcase crease-free, snag-free mulberry silk hair protection.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) seen from three-quarter back wearing a soft ivory ribbed tee applying/demonstrating Plush oversized 22-momme champagne-blush mulberry silk scrunchie (`@PRODUCT_REFERENCE`) looped gently around glossy waves.

### D. Environment, Physical Geography & Prop Continuity
Sunlit bedroom window corner (`@LOCATION_REFERENCE`) in warm morning light. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at rear-three-quarter head height, 24fps.

### F. Lighting
Warm morning window light (4800K) catching glossy hair and lustrous champagne silk.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Clean 50mm rear-three-quarter shot as `@PERSON_REFERENCE` gathers glossy hair into a loose low ponytail.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` wraps `@PRODUCT_REFERENCE` smoothly around twice, letting lush waves fan softly.

### H. Audio
Whisper-soft mulberry silk elastic stretch and serene morning bedroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thin rubber office band, tangled frizz, extra hands, or distorted hair.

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
