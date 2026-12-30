# LB-020: The Beta-Titanium Rimless Eyewear Hand-Tension Macro

Category: Luxury Brand Commercials
Subcategory: Artisanal Luxury Eyewear
Concept ID: LB-020
Target Audience: Architectural eyewear collectors aged 26–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit hinoki-wood optical bench (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts featherweight brushed-gold beta-titanium frames (`@PRODUCT_REFERENCE`), gently demonstrates the spring flexibility of its 1mm temple arm, and rests it smoothly on raw hinoki wood.

## Creative Objective

Showcase Sabae-grade titanium spring metallurgy and screwless geometric precision.

## Why This Concept Works

Demonstrating spring-back flexibility in a 1mm gold-titanium temple sells weightless engineering instantly.

## Visual Hook

White-gloved fingertips flex featherweight brushed-gold beta-titanium temples—snapping back to razor-true geometric alignment.

## Required References

- `@PERSON_REFERENCE`: Optician's gloved fingertips (`@PERSON_REFERENCE`) wearing crisp white cotton assembly gloves.
- `@PRODUCT_REFERENCE`: Featherweight Japanese brushed-gold beta-titanium geometric eyewear frame (`@PRODUCT_REFERENCE`) with beveled mineral-glass lenses and zero visible screws.
- `@LOCATION_REFERENCE`: Minimalist sunlit Kyoto-inspired hinoki-wood optical atelier bench (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Optician's gloved fingertips (`@PERSON_REFERENCE`) wearing crisp white cotton assembly gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit Kyoto-inspired hinoki-wood optical atelier bench (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Featherweight Japanese brushed-gold beta-titanium geometric eyewear frame (`@PRODUCT_REFERENCE`) with beveled mineral-glass lenses and zero visible screws)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` cradles `@PRODUCT_REFERENCE` lightly and flexes one featherweight gold temple gently outward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the temple springs cleanly back to exact symmetry as `@PERSON_REFERENCE` sets `@PRODUCT_REFERENCE` gently onto hinoki wood.

## Main Production Prompt

### A. Video Objective
Showcase Sabae-grade titanium spring metallurgy and screwless geometric precision.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Optician's gloved fingertips (`@PERSON_REFERENCE`) wearing crisp white cotton assembly gloves interacting gracefully with Featherweight Japanese brushed-gold beta-titanium geometric eyewear frame (`@PRODUCT_REFERENCE`) with beveled mineral-glass lenses and zero visible screws.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit Kyoto-inspired hinoki-wood optical atelier bench (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bench height, 24fps, crisp metallic bridge focus.

### F. Lighting
Soft natural Japanese-atelier morning daylight (5100K) grazing brushed gold titanium and hinoki grain.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` cradles `@PRODUCT_REFERENCE` lightly and flexes one featherweight gold temple gently outward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the temple springs cleanly back to exact symmetry as `@PERSON_REFERENCE` sets `@PRODUCT_REFERENCE` gently onto hinoki wood.

### H. Audio
Subtle featherlight titanium tap on hinoki wood and serene quiet optical workshop stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid chunky plastic frames, crooked bent lenses, garbled temple text, or distorted gloves.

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
