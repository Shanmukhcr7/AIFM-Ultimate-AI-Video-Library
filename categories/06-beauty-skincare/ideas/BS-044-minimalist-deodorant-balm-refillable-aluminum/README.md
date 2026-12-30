# BS-044: The Refillable Matte-Sage Aluminum Deodorant Twist

Category: Beauty and Skincare Advertisements
Subcategory: Clean Personal Care
Concept ID: BS-044
Target Audience: Eco-conscious daily essentials buyers aged 20–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit travertine bathroom ledge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls the brushed aluminum cap off a matte-sage refillable deodorant case (`@PRODUCT_REFERENCE`) and twists the creamy botanical balm smoothly upward.

## Creative Objective

Show sleek architectural bathroom permanence replacing cheap disposable plastic tubes.

## Why This Concept Works

Refillable anodized aluminum personal care looks like modern consumer tech on bathroom shelves.

## Visual Hook

Fingertips uncap a sleek anodized matte-sage aluminum cylinder and twist up smooth botanical balm—zero disposable plastic.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with natural skin texture and clean rolled linen cuff.
- `@PRODUCT_REFERENCE`: Sleek anodized matte-sage refillable aluminum deodorant stick (`@PRODUCT_REFERENCE`) twisting up creamy eucalyptus-shea balm smoothly.
- `@LOCATION_REFERENCE`: Sunlit minimalist travertine bathroom ledge (`@LOCATION_REFERENCE`) beside a folded waffle towel.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with natural skin texture and clean rolled linen cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist travertine bathroom ledge (`@LOCATION_REFERENCE`) beside a folded waffle towel)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek anodized matte-sage refillable aluminum deodorant stick (`@PRODUCT_REFERENCE`) twisting up creamy eucalyptus-shea balm smoothly)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` pulls the snug matte-sage cap smoothly off `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns the knurled bottom wheel, raising the smooth creamy botanical balm cleanly upward.

## Main Production Prompt

### A. Video Objective
Show sleek architectural bathroom permanence replacing cheap disposable plastic tubes.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with natural skin texture and clean rolled linen cuff applying/demonstrating Sleek anodized matte-sage refillable aluminum deodorant stick (`@PRODUCT_REFERENCE`) twisting up creamy eucalyptus-shea balm smoothly.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist travertine bathroom ledge (`@LOCATION_REFERENCE`) beside a folded waffle towel. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at ledge height, 24fps.

### F. Lighting
Bright morning bathroom window light (5000K) grazing anodized matte-sage aluminum.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` pulls the snug matte-sage cap smoothly off `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns the knurled bottom wheel, raising the smooth creamy botanical balm cleanly upward.

### H. Audio
Crisp anodized aluminum cap pop, silky internal twist click, and quiet morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap translucent plastic roll-on ball, garbled tube text, crumbly chalky wax, or distorted fingers.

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
