# LB-040: The Hand-Built Ash-Wood & Carbon Alpine Ski Carve

Category: Luxury Brand Commercials
Subcategory: Alpine Sport Luxury
Concept ID: LB-040
Target Audience: Alpine ski connoisseurs and winter luxury buyers aged 26–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Carving effortlessly down a sunlit glacier piste (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` leans gracefully onto the steel edges of hand-crafted ash-wood and carbon skis (`@PRODUCT_REFERENCE`), kicking fine diamond snow spray behind.

## Creative Objective

Showcase artisan wooden-topsheet ski craft in serene high-alpine motion.

## Why This Concept Works

Natural ash-wood ski grain against pure white corduroy snow looks timeless and bespoke.

## Visual Hook

Low snow-level tracking shot—hand-crafted ash-wood ski topsheets slice crisp morning corduroy snow in effortless high-alpine arcs.

## Required References

- `@PERSON_REFERENCE`: Skier (`@PERSON_REFERENCE`) wearing a tailored cream technical ski shell and matte-black helmet.
- `@PRODUCT_REFERENCE`: Hand-crafted Swiss ash-wood veneer & matte-carbon alpine carving skis (`@PRODUCT_REFERENCE`) with brushed-steel bindings.
- `@LOCATION_REFERENCE`: Crisp groomed sunlit alpine glacier piste (`@LOCATION_REFERENCE`) overlooking jagged white peaks.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Skier (`@PERSON_REFERENCE`) wearing a tailored cream technical ski shell and matte-black helmet)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp groomed sunlit alpine glacier piste (`@LOCATION_REFERENCE`) overlooking jagged white peaks)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-crafted Swiss ash-wood veneer & matte-carbon alpine carving skis (`@PRODUCT_REFERENCE`) with brushed-steel bindings)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm tracking shot framing `@PRODUCT_REFERENCE` slicing cleanly through fresh morning corduroy snow.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` transitions smoothly into the next graceful arc, fanning crisp sunlit snow crystals cleanly behind.

## Main Production Prompt

### A. Video Objective
Showcase artisan wooden-topsheet ski craft in serene high-alpine motion.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Skier (`@PERSON_REFERENCE`) wearing a tailored cream technical ski shell and matte-black helmet interacting gracefully with Hand-crafted Swiss ash-wood veneer & matte-carbon alpine carving skis (`@PRODUCT_REFERENCE`) with brushed-steel bindings.

### D. Environment, Physical Geography & Prop Continuity
Crisp groomed sunlit alpine glacier piste (`@LOCATION_REFERENCE`) overlooking jagged white peaks. Fixed spatial positions throughout.

### E. Cinematography
50mm low snow-skimming gimbal tracking beside the carving ski edges, 24fps.

### F. Lighting
Bright crisp high-alpine morning sun (5700K) catching warm ash wood veneer and sparkling snow spray.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm tracking shot framing `@PRODUCT_REFERENCE` slicing cleanly through fresh morning corduroy snow.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` transitions smoothly into the next graceful arc, fanning crisp sunlit snow crystals cleanly behind.

### H. Audio
Crisp rhythmic steel-edge snow carve hiss and pure high-alpine morning mountain wind. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid loud neon rental skis, garbled ski logos, crashing wipeout, or distorted poles.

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
