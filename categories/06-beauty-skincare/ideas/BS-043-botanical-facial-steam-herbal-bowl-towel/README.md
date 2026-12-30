# BS-043: The Chamomile & Lavender Facial Steam Ceramic Bowl

Category: Beauty and Skincare Advertisements
Subcategory: Holistic Spa Skincare
Concept ID: BS-043
Target Audience: Slow-beauty & aromatherapy patrons aged 24–55
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Leaning gently above a steaming stoneware bowl of whole chamomile and lavender (`@PRODUCT_REFERENCE`) on a sunlit oak table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` closes her eyes peacefully as warm botanical steam softens her skin.

## Creative Objective

Evoke pure botanical aromatherapy calm and natural pore-opening preparation.

## Why This Concept Works

Floating whole chamomile blossoms in steaming stoneware feel authentic, tactile, and soothing.

## Visual Hook

Delicate herbal steam carrying floating chamomile blossoms rises gently toward serene closed eyes in soft morning light.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a soft ivory linen robe with eyes serenely closed.
- `@PRODUCT_REFERENCE`: Hand-thrown stoneware bowl (`@PRODUCT_REFERENCE`) filled with steaming hot water and floating whole dried chamomile blossoms and lavender sprigs.
- `@LOCATION_REFERENCE`: Sunlit minimalist spa-room oak table (`@LOCATION_REFERENCE`) in soft morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a soft ivory linen robe with eyes serenely closed)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist spa-room oak table (`@LOCATION_REFERENCE`) in soft morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-thrown stoneware bowl (`@PRODUCT_REFERENCE`) filled with steaming hot water and floating whole dried chamomile blossoms and lavender sprigs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up of whole golden chamomile flowers floating calmly in steaming water inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle upward tilt frames `@PERSON_REFERENCE` inhaling the soothing warm botanical steam with eyes serenely closed.

## Main Production Prompt

### A. Video Objective
Evoke pure botanical aromatherapy calm and natural pore-opening preparation.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a soft ivory linen robe with eyes serenely closed applying/demonstrating Hand-thrown stoneware bowl (`@PRODUCT_REFERENCE`) filled with steaming hot water and floating whole dried chamomile blossoms and lavender sprigs.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist spa-room oak table (`@LOCATION_REFERENCE`) in soft morning light. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at bowl-to-face height, 24fps.

### F. Lighting
Warm 4700K morning window rays backlighting soft rising herbal steam.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up of whole golden chamomile flowers floating calmly in steaming water inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle upward tilt frames `@PERSON_REFERENCE` inhaling the soothing warm botanical steam with eyes serenely closed.

### H. Audio
Soft quiet herbal steam hush and serene peaceful morning spa stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid boiling chaotic cauldron bubbles, plastic kitchen bowls, extra hands, or distorted face.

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
