# BS-022: The Translucent Silk-Milled Powder Velour Puff

Category: Beauty and Skincare Advertisements
Subcategory: Complexion & Setting Powder
Concept ID: BS-022
Target Audience: Makeup lovers and oily/combination skin buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit studio vanity (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses a plush triangular ivory velour puff loaded with translucent silk powder (`@PRODUCT_REFERENCE`) gently beside her nose and under-eye, leaving a soft-focus satin finish.

## Creative Objective

Show instant soft-focus shine control without dry cakey flashback.

## Why This Concept Works

Half-face / T-zone instant shine-blur demonstrations convert powder buyers faster than anything else.

## Visual Hook

One gentle press of a plush triangular velour puff blurs harsh T-zone shine instantly into soft satin silk—zero chalky dust.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with natural luminous skin and sleek hair.
- `@PRODUCT_REFERENCE`: Minimalist brushed-gold compact holding micro-milled translucent silk setting powder (`@PRODUCT_REFERENCE`) applied with a plush triangular ivory velour puff.
- `@LOCATION_REFERENCE`: Sunlit studio dressing mirror (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with natural luminous skin and sleek hair)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit studio dressing mirror (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist brushed-gold compact holding micro-milled translucent silk setting powder (`@PRODUCT_REFERENCE`) applied with a plush triangular ivory velour puff)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the plush triangular puff of `@PRODUCT_REFERENCE` gently onto her luminous cheek.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the puff lifts cleanly away revealing soft-focus velvety satin skin with zero white flour dust.

## Main Production Prompt

### A. Video Objective
Show instant soft-focus shine control without dry cakey flashback.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with natural luminous skin and sleek hair applying/demonstrating Minimalist brushed-gold compact holding micro-milled translucent silk setting powder (`@PRODUCT_REFERENCE`) applied with a plush triangular ivory velour puff.

### D. Environment, Physical Geography & Prop Continuity
Sunlit studio dressing mirror (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at cheek-and-nose height, 24fps.

### F. Lighting
Crisp directional studio window light (5100K) clearly contrasting shiny skin before vs. soft satin after.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the plush triangular puff of `@PRODUCT_REFERENCE` gently onto her luminous cheek.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the puff lifts cleanly away revealing soft-focus velvety satin skin with zero white flour dust.

### H. Audio
Soft plush velour puff press and quiet morning studio stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant white flour dust clouds, chalky ghostly cast, garbled compact logos, or distorted fingers.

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
