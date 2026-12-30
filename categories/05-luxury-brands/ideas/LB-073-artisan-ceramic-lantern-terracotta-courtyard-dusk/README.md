# LB-073: The Perforated Clay Architectural Lantern Dusk

Category: Luxury Brand Commercials
Subcategory: Architectural Lighting & Craft
Concept ID: LB-073
Target Audience: Hospitality designers and resort homeowners aged 28–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing calmly along twilight limestone courtyard steps (`@LOCATION_REFERENCE`), a hand-carved stoneware lantern (`@PRODUCT_REFERENCE`) glows warmly from within, painting crisp geometric amber light ribbons across stone and olive leaves.

## Creative Objective

Showcase architectural ceramic lighting craft and poetic twilight atmosphere.

## Why This Concept Works

Warm geometric stone-lantern shadows against blue-hour limestone create instant architectural mood.

## Visual Hook

At blue-hour twilight, a hand-carved stoneware lantern projects warm geometric golden light ribbons smoothly across pale limestone steps.

## Required References

- `@PRODUCT_REFERENCE`: Hand-carved sculptural matte-sand stoneware cylindrical outdoor lantern (`@PRODUCT_REFERENCE`) pierced with geometric slits casting warm golden light patterns.
- `@LOCATION_REFERENCE`: Quiet twilight limestone villa courtyard steps (`@LOCATION_REFERENCE`) bordered by olive planters.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet twilight limestone villa courtyard steps (`@LOCATION_REFERENCE`) bordered by olive planters)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-carved sculptural matte-sand stoneware cylindrical outdoor lantern (`@PRODUCT_REFERENCE`) pierced with geometric slits casting warm golden light patterns)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm slider glide past warm geometric amber light ribbons painted across pale limestone steps by `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles into a calm medium close-up of `@PRODUCT_REFERENCE` glowing peacefully beside twilight olive foliage.

## Main Production Prompt

### A. Video Objective
Showcase architectural ceramic lighting craft and poetic twilight atmosphere.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Hand-carved sculptural matte-sand stoneware cylindrical outdoor lantern (`@PRODUCT_REFERENCE`) pierced with geometric slits casting warm golden light patterns.

### D. Environment, Physical Geography & Prop Continuity
Quiet twilight limestone villa courtyard steps (`@LOCATION_REFERENCE`) bordered by olive planters. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema slider gliding slowly past the glowing lantern slits, 24fps.

### F. Lighting
Cool blue-hour twilight ambient (6200K) contrasted with warm 2700K golden lantern rays.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm slider glide past warm geometric amber light ribbons painted across pale limestone steps by `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles into a calm medium close-up of `@PRODUCT_REFERENCE` glowing peacefully beside twilight olive foliage.

### H. Audio
Gentle warm evening courtyard breeze through olive leaves and serene twilight stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh blinking RGB LED lights, cheap plastic garden solar stakes, crooked steps, or garbled signs.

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
