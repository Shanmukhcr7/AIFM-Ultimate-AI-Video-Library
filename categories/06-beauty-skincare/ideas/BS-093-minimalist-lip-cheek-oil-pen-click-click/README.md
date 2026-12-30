# BS-093: The Click-Pen Botanical Lip & Cheek Gel Wand

Category: Beauty and Skincare Advertisements
Subcategory: On-the-Go Color Cosmetics
Concept ID: BS-093
Target Audience: Gen-Z & commuter beauty buyers aged 16–38
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit café marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` clicks the rear button of a sleek matte-blush serum-tint pen (`@PRODUCT_REFERENCE`) twice cleanly, watching a glossy rosewood droplet bloom onto the plush dome.

## Creative Objective

Show hygienic airless click-pen dosing and glossy serum-tint payoff.

## Why This Concept Works

Watching a glossy tint drop bloom cleanly onto a plush cushion tip on click #2 is pure beauty ASMR.

## Visual Hook

Click-click—two crisp mechanical clicks push a glossy drop of sheer rosewood serum tint cleanly onto a plush cushion dome.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with clean natural nails and casual cream knit cuff.
- `@PRODUCT_REFERENCE`: Sleek matte-blush anodized click-pen applicator (`@PRODUCT_REFERENCE`) with soft flocked cushion dome dispensing a glossy drop of sheer rosewood serum tint.
- `@LOCATION_REFERENCE`: Sunlit minimalist café marble table (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with clean natural nails and casual cream knit cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist café marble table (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-blush anodized click-pen applicator (`@PRODUCT_REFERENCE`) with soft flocked cushion dome dispensing a glossy drop of sheer rosewood serum tint)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` clicks the rear button of `@PRODUCT_REFERENCE` cleanly twice.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a glossy translucent rosewood serum drop blooms cleanly onto the plush white cushion dome.

## Main Production Prompt

### A. Video Objective
Show hygienic airless click-pen dosing and glossy serum-tint payoff.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with clean natural nails and casual cream knit cuff applying/demonstrating Sleek matte-blush anodized click-pen applicator (`@PRODUCT_REFERENCE`) with soft flocked cushion dome dispensing a glossy drop of sheer rosewood serum tint.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist café marble table (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on the flocked cushion dome, 24fps.

### F. Lighting
Bright crisp morning café sunlight (5000K) catching glossy rosewood droplet.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` clicks the rear button of `@PRODUCT_REFERENCE` cleanly twice.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a glossy translucent rosewood serum drop blooms cleanly onto the plush white cushion dome.

### H. Audio
Crisp unmistakable mechanical pen click-click and quiet morning café room tone. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid overflowing messy goo explosion, garbled pen lettering, extra fingers, or distorted nails.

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
