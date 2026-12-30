# BS-026: The Dual-Sphere Chrome Microcurrent Facial Glide

Category: Beauty and Skincare Advertisements
Subcategory: Beauty Tech & Devices
Concept ID: BS-026
Target Audience: Skincare tech buyers aged 26–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In crisp morning bathroom light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds a sleek pearl-white and dual-chrome facial toning device (`@PRODUCT_REFERENCE`) and glides both cool spheres smoothly upward along her cheekbone.

## Creative Objective

Show intuitive pain-free facial-tech ergonomics and gentle upward glide path.

## Why This Concept Works

Demonstrating the exact upward cheekbone glide removes intimidation from at-home beauty tech.

## Visual Hook

Twin mirror-chrome spheres glide smoothly upward across dewy conductive gel—sculpting cheekbones in five calm seconds.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with dewy gel-prepped skin and sleek pulled-back hair.
- `@PRODUCT_REFERENCE`: Ergonomic pearl-white & mirror-chrome dual-sphere facial sculpting toning wand (`@PRODUCT_REFERENCE`) gliding smoothly upward along cheekbone contour.
- `@LOCATION_REFERENCE`: Sunlit minimalist spa-grade bathroom mirror (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with dewy gel-prepped skin and sleek pulled-back hair)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist spa-grade bathroom mirror (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ergonomic pearl-white & mirror-chrome dual-sphere facial sculpting toning wand (`@PRODUCT_REFERENCE`) gliding smoothly upward along cheekbone contour)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` places both chrome spheres of `@PRODUCT_REFERENCE` gently beside her lower cheek.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides `@PRODUCT_REFERENCE` smoothly upward toward her temple with calm even pressure.

## Main Production Prompt

### A. Video Objective
Show intuitive pain-free facial-tech ergonomics and gentle upward glide path.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with dewy gel-prepped skin and sleek pulled-back hair applying/demonstrating Ergonomic pearl-white & mirror-chrome dual-sphere facial sculpting toning wand (`@PRODUCT_REFERENCE`) gliding smoothly upward along cheekbone contour.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist spa-grade bathroom mirror (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at cheek height, 24fps.

### F. Lighting
Bright clean morning window daylight (5100K) catching mirror-chrome spheres and dewy skin.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` places both chrome spheres of `@PRODUCT_REFERENCE` gently beside her lower cheek.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides `@PRODUCT_REFERENCE` smoothly upward toward her temple with calm even pressure.

### H. Audio
Subtle quiet electronic beep tone and serene morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flashing sci-fi electric sparks, garbled LCD device numbers, extra spheres, or distorted face.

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
