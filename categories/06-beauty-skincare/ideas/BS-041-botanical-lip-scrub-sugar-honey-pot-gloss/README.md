# BS-041: The Raw Honey & Cane-Sugar Lip Polish Pot

Category: Beauty and Skincare Advertisements
Subcategory: Lip Prep & Natural Skincare
Concept ID: BS-041
Target Audience: Clean-beauty & lip-care shoppers aged 16–40
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In warm morning light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` dabs a pinch of golden honey-and-sugar lip polish (`@PRODUCT_REFERENCE`) onto her lower lip and buffs gently with one clean fingertip.

## Creative Objective

Show edible-grade gentle lip exfoliation before matte lipstick wear.

## Why This Concept Works

Golden honey texture in frosted miniature glass pots looks delicious and tactile.

## Visual Hook

Macro close-up of golden wildflower-honey sugar polish buffing gently across lips—leaving smooth, plump satin texture.

## Required References

- `@PERSON_REFERENCE`: Model's hand & lower face (`@PERSON_REFERENCE`) with natural skin texture.
- `@PRODUCT_REFERENCE`: Tiny frosted glass pot of golden wildflower honey & fine cane-sugar lip scrub (`@PRODUCT_REFERENCE`) buffed gently across lips before wiping clean.
- `@LOCATION_REFERENCE`: Warm sunlit bathroom vanity (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model's hand & lower face (`@PERSON_REFERENCE`) with natural skin texture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit bathroom vanity (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tiny frosted glass pot of golden wildflower honey & fine cane-sugar lip scrub (`@PRODUCT_REFERENCE`) buffed gently across lips before wiping clean)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` dips one clean fingertip into the golden sugar pot of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` buffs the fine golden sugar gently across her lower lip in small circular motions.

## Main Production Prompt

### A. Video Objective
Show edible-grade gentle lip exfoliation before matte lipstick wear.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model's hand & lower face (`@PERSON_REFERENCE`) with natural skin texture applying/demonstrating Tiny frosted glass pot of golden wildflower honey & fine cane-sugar lip scrub (`@PRODUCT_REFERENCE`) buffed gently across lips before wiping clean.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit bathroom vanity (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro at lip height, 24fps.

### F. Lighting
Warm 4600K morning sunbeams glowing through golden honey sugar crystals.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` dips one clean fingertip into the golden sugar pot of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` buffs the fine golden sugar gently across her lower lip in small circular motions.

### H. Audio
Subtle delicate sugar-crystal lip buff and quiet morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid chunky jagged rock salt, bleeding chapped skin, garbled jar labels, or distorted fingers.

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
