# BS-098: The Raw Honey & Green-Tea Gel Cleanser Silk Wash

Category: Beauty and Skincare Advertisements
Subcategory: Daily Cleansers
Concept ID: BS-098
Target Audience: Clean-beauty & acne-friendly skincare buyers aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Over a sunlit ceramic basin (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pumps clear golden honey-and-green-tea gel cleanser (`@PRODUCT_REFERENCE`) onto damp palms and works it gently into soft silky micro-bubbles.

## Creative Objective

Show gentle pH-balanced honey gel clarity and cushiony non-stripping lather.

## Why This Concept Works

Clear golden honey-gel viscosity catching morning sun looks pure and soothing.

## Visual Hook

Clear golden raw-honey gel ribbons onto damp palms—building gentle pH-balanced silky micro-bubbles with zero tight skin.

## Required References

- `@PERSON_REFERENCE`: Hands (`@PERSON_REFERENCE`) over a sunlit white ceramic bathroom basin.
- `@PRODUCT_REFERENCE`: Clear golden raw-honey & green-tea pH-balanced gel cleanser (`@PRODUCT_REFERENCE`) ribboning onto damp palms and building soft silky micro-bubbles.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom ceramic basin (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hands (`@PERSON_REFERENCE`) over a sunlit white ceramic bathroom basin)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom ceramic basin (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clear golden raw-honey & green-tea pH-balanced gel cleanser (`@PRODUCT_REFERENCE`) ribboning onto damp palms and building soft silky micro-bubbles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of gleaming clear golden honey gel (`@PRODUCT_REFERENCE`) pooled on `@PERSON_REFERENCE`'s damp palm.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle palm circles whip the golden gel into cushiony fine micro-bubbles.

## Main Production Prompt

### A. Video Objective
Show gentle pH-balanced honey gel clarity and cushiony non-stripping lather.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hands (`@PERSON_REFERENCE`) over a sunlit white ceramic bathroom basin applying/demonstrating Clear golden raw-honey & green-tea pH-balanced gel cleanser (`@PRODUCT_REFERENCE`) ribboning onto damp palms and building soft silky micro-bubbles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom ceramic basin (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked over damp palms, 24fps.

### F. Lighting
Warm crisp morning window light (4900K) glowing through clear golden honey gel.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of gleaming clear golden honey gel (`@PRODUCT_REFERENCE`) pooled on `@PERSON_REFERENCE`'s damp palm.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle palm circles whip the golden gel into cushiony fine micro-bubbles.

### H. Audio
Soft silky gel-to-foam palm rub and serene quiet morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant harsh dish-soap foam, murky brown mud, garbled bottle labels, or distorted fingers.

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
