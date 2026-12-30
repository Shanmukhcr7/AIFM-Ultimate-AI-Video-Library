# BS-039: The Reusable Bamboo-Velvet Pad Micellar Cleanse

Category: Beauty and Skincare Advertisements
Subcategory: Eco-Friendly Cleansing
Concept ID: BS-039
Target Audience: Clean-beauty & zero-waste skincare buyers aged 18–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit bathroom vanity (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds a damp bamboo-velour reusable cleansing pad (`@PRODUCT_REFERENCE`) gently over her cheek and sweeps softly outward with zero friction.

## Creative Objective

Show zero-waste softness replacing scratchy disposable cotton balls.

## Why This Concept Works

Soft zero-tug cleansing sweeps resonate strongly with sensitive-skin eco-buyers.

## Visual Hook

Macro close-up of cloud-soft reusable bamboo-velour sweeping away evening lip tint in one gentle zero-tug glide.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a clean ivory spa headband.
- `@PRODUCT_REFERENCE`: Ultra-soft unbleached bamboo-velour reusable cleansing round (`@PRODUCT_REFERENCE`) saturated gently with clear botanical micellar water.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom vanity (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a clean ivory spa headband)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom vanity (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-soft unbleached bamboo-velour reusable cleansing round (`@PRODUCT_REFERENCE`) saturated gently with clear botanical micellar water)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` presses `@PRODUCT_REFERENCE` gently onto her cheek for two calm seconds.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides `@PRODUCT_REFERENCE` smoothly outward, leaving clean fresh dewy skin.

## Main Production Prompt

### A. Video Objective
Show zero-waste softness replacing scratchy disposable cotton balls.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a clean ivory spa headband applying/demonstrating Ultra-soft unbleached bamboo-velour reusable cleansing round (`@PRODUCT_REFERENCE`) saturated gently with clear botanical micellar water.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom vanity (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm portrait close-up at cheek height, 24fps.

### F. Lighting
Soft warm morning window light (4900K) grazing plush unbleached bamboo velour.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` presses `@PRODUCT_REFERENCE` gently onto her cheek for two calm seconds.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides `@PRODUCT_REFERENCE` smoothly outward, leaving clean fresh dewy skin.

### H. Audio
Whisper-soft damp bamboo-velour brush and quiet morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh red rubbed skin, frayed messy cotton strings, extra hands, or distorted face.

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
