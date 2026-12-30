# BS-078: The French Lavender & Cedar Pillow Mist Evening Spray

Category: Beauty and Skincare Advertisements
Subcategory: Sleep & Aromatherapy
Concept ID: BS-078
Target Audience: Wellness sleepers and luxury gift buyers aged 24–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In soft evening bedside light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` mists two fine clouds of French lavender & cedarwood pillow spray (`@PRODUCT_REFERENCE`) gently above crisp white cotton pillows before turning down the duvet.

## Creative Objective

Sell calming bedtime sensory transition and dark-glass apothecary beauty.

## Why This Concept Works

Soft bedside lamp glow + fine mist settling onto crisp turned-down white pillows feels deeply restful.

## Visual Hook

Evening bedside lamp light catches a delicate cloud of French lavender & cedarwood mist drifting softly onto crisp white pillows.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere pajama cuff.
- `@PRODUCT_REFERENCE`: Dark-violet apothecary glass lavender & cedarwood linen pillow mist (`@PRODUCT_REFERENCE`) spraying a soft cloud over freshly turned white cotton sheets.
- `@LOCATION_REFERENCE`: Warm evening boutique bedroom (`@LOCATION_REFERENCE`) lit by a soft dim bedside lamp.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere pajama cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening boutique bedroom (`@LOCATION_REFERENCE`) lit by a soft dim bedside lamp)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dark-violet apothecary glass lavender & cedarwood linen pillow mist (`@PRODUCT_REFERENCE`) spraying a soft cloud over freshly turned white cotton sheets)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Clean 50mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` gently above crisp white pillows.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, two fine backlit mist clouds settle softly across the turned-down linen.

## Main Production Prompt

### A. Video Objective
Sell calming bedtime sensory transition and dark-glass apothecary beauty.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere pajama cuff applying/demonstrating Dark-violet apothecary glass lavender & cedarwood linen pillow mist (`@PRODUCT_REFERENCE`) spraying a soft cloud over freshly turned white cotton sheets.

### D. Environment, Physical Geography & Prop Continuity
Warm evening boutique bedroom (`@LOCATION_REFERENCE`) lit by a soft dim bedside lamp. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at pillow height, 24fps.

### F. Lighting
Warm 2800K bedside lamp backlighting soft mist droplets over crisp white linen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Clean 50mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` gently above crisp white pillows.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, two fine backlit mist clouds settle softly across the turned-down linen.

### H. Audio
Crisp airy micro-mist spritz-spritz and serene quiet nighttime bedroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wet soaking water stains on pillow, garbled bottle labels, extra hands, or harsh overhead glare.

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
