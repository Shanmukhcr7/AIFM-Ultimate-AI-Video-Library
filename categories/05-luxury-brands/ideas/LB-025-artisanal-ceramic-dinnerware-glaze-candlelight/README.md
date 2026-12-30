# LB-025: The Hand-Thrown Stoneware Table Candlelit Pour

Category: Luxury Brand Commercials
Subcategory: Luxury Hospitality & Dining
Concept ID: LB-025
Target Audience: Fine-dining hosts, interior stylists, and tableware collectors aged 26–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At an intimate candlelit limestone dining table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours chilled clear water smoothly from a hand-thrown speckled stoneware carafe (`@PRODUCT_REFERENCE`) into a delicate hand-blown tumbler beside beeswax tapers.

## Creative Objective

Sell tactile organic-luxury dining hospitality over stiff formal silver.

## Why This Concept Works

Beeswax taper glow on speckled stoneware and raw linen defines modern European fine-dining aesthetics.

## Visual Hook

Warm beeswax candlelight dances across hand-thrown speckled stoneware and raw Belgian linen during an unhurried evening pour.

## Required References

- `@PERSON_REFERENCE`: Host's hand (`@PERSON_REFERENCE`) wearing a clean charcoal linen sleeve cuff.
- `@PRODUCT_REFERENCE`: Handmade speckled cream-and-ash stoneware carafe and nested coupe plates (`@PRODUCT_REFERENCE`) arranged cleanly on natural raw Belgian linen tablecloth.
- `@LOCATION_REFERENCE`: Intimate candlelit evening architectural limestone dining room (`@LOCATION_REFERENCE`) with beeswax taper candles glowing softly.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hand (`@PERSON_REFERENCE`) wearing a clean charcoal linen sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Intimate candlelit evening architectural limestone dining room (`@LOCATION_REFERENCE`) with beeswax taper candles glowing softly)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Handmade speckled cream-and-ash stoneware carafe and nested coupe plates (`@PRODUCT_REFERENCE`) arranged cleanly on natural raw Belgian linen tablecloth)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Warm 50mm close-up as `@PERSON_REFERENCE` lifts the speckled stoneware carafe (`@PRODUCT_REFERENCE`) beside glowing beeswax tapers.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, chilled clear water arcs smoothly into the delicate glass tumbler catching warm candle reflections.

## Main Production Prompt

### A. Video Objective
Sell tactile organic-luxury dining hospitality over stiff formal silver.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Host's hand (`@PERSON_REFERENCE`) wearing a clean charcoal linen sleeve cuff interacting gracefully with Handmade speckled cream-and-ash stoneware carafe and nested coupe plates (`@PRODUCT_REFERENCE`) arranged cleanly on natural raw Belgian linen tablecloth.

### D. Environment, Physical Geography & Prop Continuity
Intimate candlelit evening architectural limestone dining room (`@LOCATION_REFERENCE`) with beeswax taper candles glowing softly. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at table eye-level, 24fps, warm shallow candlelight bokeh.

### F. Lighting
Warm 2600K beeswax taper candlelight flickering gently across speckled ceramic glaze and Belgian linen.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Warm 50mm close-up as `@PERSON_REFERENCE` lifts the speckled stoneware carafe (`@PRODUCT_REFERENCE`) beside glowing beeswax tapers.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, chilled clear water arcs smoothly into the delicate glass tumbler catching warm candle reflections.

### H. Audio
Crisp chilled water pour into thin glass, soft linen brush, and serene intimate evening room stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh overhead fluorescent light, garbled wine labels, messy cluttered dishes, or distorted hands.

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
