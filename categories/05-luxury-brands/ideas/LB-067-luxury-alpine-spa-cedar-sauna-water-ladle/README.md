# LB-067: The Nordic Thermowood Sauna Copper Ladle Steam

Category: Luxury Brand Commercials
Subcategory: Architectural Wellness & Hospitality
Concept ID: LB-067
Target Audience: Luxury spa travelers and architectural sauna builders aged 28–62
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a panoramic glass-walled cedar sauna (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours a copper ladle of clear water slowly over hot volcanic stones (`@PRODUCT_REFERENCE`), sending soft sunlit steam billowing gently toward the misty fjord view.

## Creative Objective

Showcase Nordic architectural wellness serenity and multisensory steam ritual.

## Why This Concept Works

Sizzling water hitting dark stones in front of a panoramic snowy fjord window is pure luxury wellness.

## Visual Hook

Clear spring water hits hot dark olivine stones—erupting into soft luminous cedar-scented steam before a vast misty fjord window.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with natural skin texture holding a wooden-handled copper sauna ladle.
- `@PRODUCT_REFERENCE`: Architectural clear-cedar Nordic panoramic sauna (`@PRODUCT_REFERENCE`) with dark volcanic olivine stones glowing warmly beneath a copper water ladle.
- `@LOCATION_REFERENCE`: Minimalist glass-walled alpine fjord sauna overlooking misty snow-dusted pines (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with natural skin texture holding a wooden-handled copper sauna ladle)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist glass-walled alpine fjord sauna overlooking misty snow-dusted pines (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural clear-cedar Nordic panoramic sauna (`@PRODUCT_REFERENCE`) with dark volcanic olivine stones glowing warmly beneath a copper water ladle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` tilts the brushed-copper ladle slowly above dark volcanic stones inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear water vaporizes immediately into a soft luminous steam cloud rising gently past the cedar slats.

## Main Production Prompt

### A. Video Objective
Showcase Nordic architectural wellness serenity and multisensory steam ritual.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with natural skin texture holding a wooden-handled copper sauna ladle interacting gracefully with Architectural clear-cedar Nordic panoramic sauna (`@PRODUCT_REFERENCE`) with dark volcanic olivine stones glowing warmly beneath a copper water ladle.

### D. Environment, Physical Geography & Prop Continuity
Minimalist glass-walled alpine fjord sauna overlooking misty snow-dusted pines (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at bench height facing the panoramic glass, 24fps.

### F. Lighting
Warm 2800K recessed cedar under-bench glow contrasting with cool blue misty alpine fjord light outside.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` tilts the brushed-copper ladle slowly above dark volcanic stones inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear water vaporizes immediately into a soft luminous steam cloud rising gently past the cedar slats.

### H. Audio
Crisp unmistakable water-on-hot-stones sizzle-hissss and serene quiet Nordic cedar stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant opaque fog hiding everything, plastic bucket, garbled spa signage, or distorted fingers.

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

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
