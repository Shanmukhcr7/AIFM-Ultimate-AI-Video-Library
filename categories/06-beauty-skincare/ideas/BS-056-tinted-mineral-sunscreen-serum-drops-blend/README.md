# BS-056: The Radiant Tinted Mineral SPF Skin-Tint Drops

Category: Beauty and Skincare Advertisements
Subcategory: SPF & Skin Tints
Concept ID: BS-056
Target Audience: No-makeup-makeup & daily SPF buyers aged 20–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in natural balcony daylight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` dots three weightless drops of tinted mineral SPF serum (`@PRODUCT_REFERENCE`) onto her cheek and blends effortlessly with fingertips into natural sunlit radiance.

## Creative Objective

Showcase sheer breathable skin-tint coverage paired with daily zinc sun protection.

## Why This Concept Works

Skin-tint SPF hybrids replace heavy foundations; live daylight blending proves zero cakey texture.

## Visual Hook

Three weightless drops of tinted mineral SPF melt seamlessly into olive skin—evening tone gently while keeping real skin texture alive.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with warm olive skin tone and natural skin texture.
- `@PRODUCT_REFERENCE`: Weightless sheer-tint zinc mineral SPF 45 serum drops (`@PRODUCT_REFERENCE`) dotted onto cheek and blended evenly with fingertips into second-skin radiance.
- `@LOCATION_REFERENCE`: Sunlit balcony doorway (`@LOCATION_REFERENCE`) in crisp natural daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with warm olive skin tone and natural skin texture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit balcony doorway (`@LOCATION_REFERENCE`) in crisp natural daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Weightless sheer-tint zinc mineral SPF 45 serum drops (`@PRODUCT_REFERENCE`) dotted onto cheek and blended evenly with fingertips into second-skin radiance)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up showing three sheer tinted drops of `@PRODUCT_REFERENCE` on `@PERSON_REFERENCE`'s cheek.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` blends `@PRODUCT_REFERENCE` smoothly outward with fingertips into a seamless radiant second-skin finish.

## Main Production Prompt

### A. Video Objective
Showcase sheer breathable skin-tint coverage paired with daily zinc sun protection.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with warm olive skin tone and natural skin texture applying/demonstrating Weightless sheer-tint zinc mineral SPF 45 serum drops (`@PRODUCT_REFERENCE`) dotted onto cheek and blended evenly with fingertips into second-skin radiance.

### D. Environment, Physical Geography & Prop Continuity
Sunlit balcony doorway (`@LOCATION_REFERENCE`) in crisp natural daylight. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at cheek height, 24fps.

### F. Lighting
Natural crisp morning balcony daylight (5100K) preserving realistic skin pores.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up showing three sheer tinted drops of `@PRODUCT_REFERENCE` on `@PERSON_REFERENCE`'s cheek.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` blends `@PRODUCT_REFERENCE` smoothly outward with fingertips into a seamless radiant second-skin finish.

### H. Audio
Soft smooth serum blend on skin and quiet morning balcony birdsong. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid heavy opaque pancake mask foundation, orange oxidized streak, extra fingers, or blurred skin filter.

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
