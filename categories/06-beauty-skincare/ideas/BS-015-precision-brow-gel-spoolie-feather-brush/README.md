# BS-015: The Micro-Spoolie Feathered Brow Lift Macro

Category: Beauty and Skincare Advertisements
Subcategory: Eye & Brow Cosmetics
Concept ID: BS-015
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

In crisp morning daylight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` brushes her natural eyebrow hairs gently upward and outward with a tiny tapered micro-spoolie (`@PRODUCT_REFERENCE`), sculpting clean feathered lift.

## Creative Objective

Showcase flake-free flexible hold and natural feathered brow separation.

## Why This Concept Works

Close-up brow-spoolie upward brushing satisfies precision makeup viewers instantly.

## Visual Hook

Extreme macro of a tiny tapered micro-spoolie brushing natural brow hairs upward into effortless feathered lift—zero flaky white crunch.

## Required References

- `@PERSON_REFERENCE`: Model's upper face (`@PERSON_REFERENCE`) with natural skin pores and crisp natural eyebrow hairs.
- `@PRODUCT_REFERENCE`: Ultra-slim tapered micro-spoolie brow wand (`@PRODUCT_REFERENCE`) coated in clear weightless sculpting brow serum gel.
- `@LOCATION_REFERENCE`: Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`) in crisp daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model's upper face (`@PERSON_REFERENCE`) with natural skin pores and crisp natural eyebrow hairs)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`) in crisp daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-slim tapered micro-spoolie brow wand (`@PRODUCT_REFERENCE`) coated in clear weightless sculpting brow serum gel)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Extreme 85mm close-up as `@PERSON_REFERENCE` places the tiny tapered micro-spoolie of `@PRODUCT_REFERENCE` at the inner brow root.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` combs smoothly upward and outward, leaving cleanly separated, naturally lifted brow hairs.

## Main Production Prompt

### A. Video Objective
Showcase flake-free flexible hold and natural feathered brow separation.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model's upper face (`@PERSON_REFERENCE`) with natural skin pores and crisp natural eyebrow hairs applying/demonstrating Ultra-slim tapered micro-spoolie brow wand (`@PRODUCT_REFERENCE`) coated in clear weightless sculpting brow serum gel.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`) in crisp daylight. Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on eye and brow ridge, 24fps.

### F. Lighting
Crisp morning window daylight (5200K) catching individual natural brow hairs and skin pores.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Extreme 85mm close-up as `@PERSON_REFERENCE` places the tiny tapered micro-spoolie of `@PRODUCT_REFERENCE` at the inner brow root.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` combs smoothly upward and outward, leaving cleanly separated, naturally lifted brow hairs.

### H. Audio
Whisper-soft micro-bristle brush sound and quiet morning room stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid blocky tattooed sharpie brows, flaky white glue clumps, extra eyelashes, or distorted eye.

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
