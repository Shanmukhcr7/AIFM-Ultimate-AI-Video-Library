# BS-047: The Rose-Quartz Mushroom Stone Under-Eye Press

Category: Beauty and Skincare Advertisements
Subcategory: Facial Tools & De-Puffing
Concept ID: BS-047
Target Audience: Holistic skincare buyers aged 20–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In crisp morning window light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides a cool carved rose-quartz mushroom stone (`@PRODUCT_REFERENCE`) lightly beneath her lower lash line in smooth outward sweeps.

## Creative Objective

Showcase charming ergonomic eye-stone shape and gentle cooling drainage.

## Why This Concept Works

Mushroom-shaped rose quartz eye stones look jewel-like and immediately explain their own use.

## Visual Hook

A cool carved rose-quartz mushroom stone glides gently beneath morning eyes—soothing puffiness in crisp sunlight.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with natural morning skin and hair pulled neatly back.
- `@PRODUCT_REFERENCE`: Carved translucent blush rose-quartz mushroom-shaped facial eye stone (`@PRODUCT_REFERENCE`) resting gently beneath the inner eye.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom window (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with natural morning skin and hair pulled neatly back)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom window (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Carved translucent blush rose-quartz mushroom-shaped facial eye stone (`@PRODUCT_REFERENCE`) resting gently beneath the inner eye)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` rests the cool rounded dome of `@PRODUCT_REFERENCE` gently below her inner eye.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides `@PRODUCT_REFERENCE` smoothly outward toward her temple in one calm stroke.

## Main Production Prompt

### A. Video Objective
Showcase charming ergonomic eye-stone shape and gentle cooling drainage.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with natural morning skin and hair pulled neatly back applying/demonstrating Carved translucent blush rose-quartz mushroom-shaped facial eye stone (`@PRODUCT_REFERENCE`) resting gently beneath the inner eye.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom window (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at under-eye height, 24fps.

### F. Lighting
Warm 4800K morning window light glowing softly through translucent pink rose quartz.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` rests the cool rounded dome of `@PRODUCT_REFERENCE` gently below her inner eye.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides `@PRODUCT_REFERENCE` smoothly outward toward her temple in one calm stroke.

### H. Audio
Serene quiet morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bright neon plastic toy mushroom, harsh red irritated skin, extra stones, or distorted eye.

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
