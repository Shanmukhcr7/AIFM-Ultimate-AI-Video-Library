# BS-064: The Clear Dew-Balm Highlight Stick Cheekbone Gleam

Category: Beauty and Skincare Advertisements
Subcategory: Glass-Skin Makeup
Concept ID: BS-064
Target Audience: Clean-beauty & minimalist makeup buyers aged 18–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside a sunlit loft window (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides a translucent crystal-clear moisture-balm highlight stick (`@PRODUCT_REFERENCE`) gently once along her upper cheekbone, catching crisp specular window light.

## Creative Objective

Show zero-glitter wet-look glass-skin balm highlight.

## Why This Concept Works

Clear balm sticks creating pure specular light bounce without shimmer flakes look ultra-editorial.

## Visual Hook

One crystal-clear moisture-balm swipe creates pure wet-look glass-skin reflection—zero shimmer particles, pure light.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with natural skin pores turning gently in sunlight.
- `@PRODUCT_REFERENCE`: Translucent crystal-clear botanical moisture-balm highlight stick (`@PRODUCT_REFERENCE`) swept once along the upper cheekbone for wet-look glass skin.
- `@LOCATION_REFERENCE`: Sunlit minimalist loft window (`@LOCATION_REFERENCE`) in crisp afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with natural skin pores turning gently in sunlight)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist loft window (`@LOCATION_REFERENCE`) in crisp afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Translucent crystal-clear botanical moisture-balm highlight stick (`@PRODUCT_REFERENCE`) swept once along the upper cheekbone for wet-look glass skin)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches the crystal-clear rounded balm dome of `@PRODUCT_REFERENCE` gently to her cheekbone.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps `@PRODUCT_REFERENCE` cleanly upward, leaving a luminous wet-look glass-skin reflection.

## Main Production Prompt

### A. Video Objective
Show zero-glitter wet-look glass-skin balm highlight.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with natural skin pores turning gently in sunlight applying/demonstrating Translucent crystal-clear botanical moisture-balm highlight stick (`@PRODUCT_REFERENCE`) swept once along the upper cheekbone for wet-look glass skin.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist loft window (`@LOCATION_REFERENCE`) in crisp afternoon light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro locked on the upper cheekbone, 24fps.

### F. Lighting
Warm crisp afternoon window light (4800K) creating a sharp specular ribbon across balm-kissed skin.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches the crystal-clear rounded balm dome of `@PRODUCT_REFERENCE` gently to her cheekbone.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps `@PRODUCT_REFERENCE` cleanly upward, leaving a luminous wet-look glass-skin reflection.

### H. Audio
Serene quiet sunlit room stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid chunky silver craft glitter, sticky hair sticking to face, garbled tube text, or blurred skin.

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
