# BS-023: The Silicone Scalp Massager & Rosemary Root Elixir

Category: Beauty and Skincare Advertisements
Subcategory: Scalp Care & Hair Growth
Concept ID: BS-023
Target Audience: Hair-wellness buyers aged 20–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In crisp morning spa light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` parts her hair, dots lightweight rosemary root elixir onto her scalp, and glides a soft matte-sage silicone scalp massager (`@PRODUCT_REFERENCE`) in relaxing slow circles.

## Creative Objective

Show soothing scalp-circulation ritual and non-greasy water-light elixir texture.

## Why This Concept Works

Scalp-care rituals combining dropper + silicone massager are booming in hair wellness.

## Visual Hook

Fingertips part clean hair, apply two drops of botanical rosemary root elixir, and glide a soft-cone silicone scalp massager in slow circles.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with parted damp hair wearing a clean cream spa wrap.
- `@PRODUCT_REFERENCE`: Ergonomic matte-sage soft-cone silicone scalp massager (`@PRODUCT_REFERENCE`) paired with a glass rosemary root-elixir dropper.
- `@LOCATION_REFERENCE`: Sunlit minimalist spa bathroom (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with parted damp hair wearing a clean cream spa wrap)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist spa bathroom (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ergonomic matte-sage soft-cone silicone scalp massager (`@PRODUCT_REFERENCE`) paired with a glass rosemary root-elixir dropper)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` parts hair cleanly and applies two clear drops of rosemary elixir.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` places the soft-cone matte-sage massager (`@PRODUCT_REFERENCE`) gently on the scalp and rotates in slow relaxing circles.

## Main Production Prompt

### A. Video Objective
Show soothing scalp-circulation ritual and non-greasy water-light elixir texture.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with parted damp hair wearing a clean cream spa wrap applying/demonstrating Ergonomic matte-sage soft-cone silicone scalp massager (`@PRODUCT_REFERENCE`) paired with a glass rosemary root-elixir dropper.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist spa bathroom (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at crown/part-line height, 24fps.

### F. Lighting
Soft morning bathroom window light (5000K) grazing glossy hair and matte-sage silicone cones.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` parts hair cleanly and applies two clear drops of rosemary elixir.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` places the soft-cone matte-sage massager (`@PRODUCT_REFERENCE`) gently on the scalp and rotates in slow relaxing circles.

### H. Audio
Soft soothing silicone massage rub and serene quiet morning spa stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid pulling tangled hair, greasy oil slick, garbled bottle labels, or distorted fingers.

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
