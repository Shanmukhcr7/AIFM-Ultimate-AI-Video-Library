# BS-028: The Ergonomic Matte-Rose-Gold Eyelash Curler Lift

Category: Beauty and Skincare Advertisements
Subcategory: Eye Tools & Precision Beauty
Concept ID: BS-028
Target Audience: Everyday makeup buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In bright morning vanity light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` aligns a precision matte-rose-gold eyelash curler (`@PRODUCT_REFERENCE`) cleanly at the base of her natural lashes and pulses gently twice for soft upward curl.

## Creative Objective

Show pinch-free ergonomic silicone cushion and natural lash-opening lift.

## Why This Concept Works

Clean bare-lash curl lifts look immediately dramatic without heavy falsies.

## Visual Hook

Extreme macro of a contoured rose-gold eyelash curler gently lifting natural bare lashes upward in one pinch-free pulse.

## Required References

- `@PERSON_REFERENCE`: Model's upper eye (`@PERSON_REFERENCE`) with clean bare skin and natural straight lashes.
- `@PRODUCT_REFERENCE`: Precision contoured matte-rose-gold stainless eyelash curler (`@PRODUCT_REFERENCE`) with plush cream silicone cushion pad.
- `@LOCATION_REFERENCE`: Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model's upper eye (`@PERSON_REFERENCE`) with clean bare skin and natural straight lashes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Precision contoured matte-rose-gold stainless eyelash curler (`@PRODUCT_REFERENCE`) with plush cream silicone cushion pad)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` positions the plush silicone pad of `@PRODUCT_REFERENCE` cleanly at the base of her bare lashes.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` squeezes gently and releases, revealing lifted fanned-out natural lashes.

## Main Production Prompt

### A. Video Objective
Show pinch-free ergonomic silicone cushion and natural lash-opening lift.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model's upper eye (`@PERSON_REFERENCE`) with clean bare skin and natural straight lashes applying/demonstrating Precision contoured matte-rose-gold stainless eyelash curler (`@PRODUCT_REFERENCE`) with plush cream silicone cushion pad.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on the eye and lash line, 24fps.

### F. Lighting
Bright clean morning window daylight (5200K) catching natural eyelashes and rose-gold metal.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` positions the plush silicone pad of `@PRODUCT_REFERENCE` cleanly at the base of her bare lashes.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` squeezes gently and releases, revealing lifted fanned-out natural lashes.

### H. Audio
Soft delicate silicone pad press and quiet morning vanity stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid pulling clamped eyelids, fake spider mascara clumps, extra curler arms, or distorted eye.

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
