# BS-060: The Cryo Stainless-Steel Facial Roller Morning Sweep

Category: Beauty and Skincare Advertisements
Subcategory: Cryo Tools & De-Puffing
Concept ID: BS-060
Target Audience: Morning-routine skincare buyers aged 20–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In crisp morning bathroom light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rolls a chilled frost-beaded stainless-steel cryo facial roller (`@PRODUCT_REFERENCE`) smoothly upward along her jawline and cheekbone.

## Creative Objective

Show hygienic non-porous stainless cryo cooling over watery messy ice cubes.

## Why This Concept Works

Fine frost beads on brushed stainless steel gliding over skin visually convey instant cooling relief.

## Visual Hook

Frost-beaded chilled surgical stainless steel glides smoothly upward along the jawline—waking tired morning skin instantly.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a clean cream knit robe with fresh morning skin.
- `@PRODUCT_REFERENCE`: Chilled matte-brushed surgical stainless-steel facial cryo roller (`@PRODUCT_REFERENCE`) coated in fine frosty morning condensation.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a clean cream knit robe with fresh morning skin)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Chilled matte-brushed surgical stainless-steel facial cryo roller (`@PRODUCT_REFERENCE`) coated in fine frosty morning condensation)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of frost-kissed brushed steel on `@PRODUCT_REFERENCE` resting gently at `@PERSON_REFERENCE`'s chin.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` rolls smoothly upward toward her ear, leaving fresh invigorated morning glow.

## Main Production Prompt

### A. Video Objective
Show hygienic non-porous stainless cryo cooling over watery messy ice cubes.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a clean cream knit robe with fresh morning skin applying/demonstrating Chilled matte-brushed surgical stainless-steel facial cryo roller (`@PRODUCT_REFERENCE`) coated in fine frosty morning condensation.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at jawline height, 24fps.

### F. Lighting
Crisp cool-neutral morning daylight (5300K) catching frosted steel condensation.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of frost-kissed brushed steel on `@PRODUCT_REFERENCE` resting gently at `@PERSON_REFERENCE`'s chin.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` rolls smoothly upward toward her ear, leaving fresh invigorated morning glow.

### H. Audio
Whisper-quiet smooth bearing roll and serene morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid melting dripping messy ice blocks, cheap plastic roller squeaks, extra rollers, or distorted jawline.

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
