# BS-051: The Overnight Gel-Cream Sleeping Mask Glow

Category: Beauty and Skincare Advertisements
Subcategory: Overnight Recovery Masks
Concept ID: BS-051
Target Audience: Busy skincare buyers seeking effortless overnight glow aged 22–52
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In warm evening bedroom light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` smooths a thin sheer layer of translucent chamomile sleeping gel-mask (`@PRODUCT_REFERENCE`) across her cheek, letting it set into a dry-touch satin veil.

## Creative Objective

Show zero-transfer pillow-safe overnight mask absorption.

## Why This Concept Works

Every buyer worries overnight masks stick to pillowcases; proving dry-touch satin set solves it.

## Visual Hook

One sheer cooling layer of translucent chamomile sleeping mask absorbs cleanly in evening light—no pillow transfer, pure morning bounce.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a clean champagne silk pajama shirt with hair loosely pinned up.
- `@PRODUCT_REFERENCE`: Weightless translucent-lavender chamomile overnight sleeping gel-mask (`@PRODUCT_REFERENCE`) smoothed thinly over cheeks before bed.
- `@LOCATION_REFERENCE`: Warm evening boutique bedroom vanity (`@LOCATION_REFERENCE`) lit by a soft bedside lamp.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a clean champagne silk pajama shirt with hair loosely pinned up)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening boutique bedroom vanity (`@LOCATION_REFERENCE`) lit by a soft bedside lamp)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Weightless translucent-lavender chamomile overnight sleeping gel-mask (`@PRODUCT_REFERENCE`) smoothed thinly over cheeks before bed)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` glides a thin translucent veil of `@PRODUCT_REFERENCE` smoothly across her cheek.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the lightweight gel-mask settles into a non-sticky luminous satin finish.

## Main Production Prompt

### A. Video Objective
Show zero-transfer pillow-safe overnight mask absorption.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a clean champagne silk pajama shirt with hair loosely pinned up applying/demonstrating Weightless translucent-lavender chamomile overnight sleeping gel-mask (`@PRODUCT_REFERENCE`) smoothed thinly over cheeks before bed.

### D. Environment, Physical Geography & Prop Continuity
Warm evening boutique bedroom vanity (`@LOCATION_REFERENCE`) lit by a soft bedside lamp. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait close-up at cheek height, 24fps.

### F. Lighting
Warm 3000K bedside lamp light grazing smooth satin cheek sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` glides a thin translucent veil of `@PRODUCT_REFERENCE` smoothly across her cheek.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the lightweight gel-mask settles into a non-sticky luminous satin finish.

### H. Audio
Soft smooth cream glide and serene quiet evening bedroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick white clay mask paste, sticky glue shine, extra fingers, or blurred skin.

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
