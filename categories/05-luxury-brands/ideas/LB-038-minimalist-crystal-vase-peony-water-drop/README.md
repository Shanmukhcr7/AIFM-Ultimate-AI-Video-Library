# LB-038: The Hand-Cut Crystal Vase Single White Peony

Category: Luxury Brand Commercials
Subcategory: Crystal & Floral Hospitality
Concept ID: LB-038
Target Audience: Luxury home-decor buyers and floral stylists aged 26–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit travertine entryway console (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lowers one lush blush-white peony stem smoothly into a heavy fluted optical-crystal vase (`@PRODUCT_REFERENCE`), catching morning prism light.

## Creative Objective

Showcase optical-crystal clarity and serene minimalist floral ritual.

## Why This Concept Works

One single peony dropping gracefully into fluted crystal water feels calm, pure, and aspirational.

## Visual Hook

Fingertips lower one lush blush-white peony stem cleanly into fluted crystal water—sending gentle silver bubbles up the glass.

## Required References

- `@PERSON_REFERENCE`: Florist's hand (`@PERSON_REFERENCE`) wearing a clean cream linen cuff.
- `@PRODUCT_REFERENCE`: Heavy architectural fluted optical-crystal cylinder vase (`@PRODUCT_REFERENCE`) filled halfway with crystal-clear water.
- `@LOCATION_REFERENCE`: Sunlit pale-travertine entryway console (`@LOCATION_REFERENCE`) with warm morning window light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Florist's hand (`@PERSON_REFERENCE`) wearing a clean cream linen cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pale-travertine entryway console (`@LOCATION_REFERENCE`) with warm morning window light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy architectural fluted optical-crystal cylinder vase (`@PRODUCT_REFERENCE`) filled halfway with crystal-clear water)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of `@PRODUCT_REFERENCE` glowing cleanly in morning prism light on pale travertine.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers the lush white peony stem smoothly into the clear water as tiny silver air bubbles shimmer.

## Main Production Prompt

### A. Video Objective
Showcase optical-crystal clarity and serene minimalist floral ritual.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Florist's hand (`@PERSON_REFERENCE`) wearing a clean cream linen cuff interacting gracefully with Heavy architectural fluted optical-crystal cylinder vase (`@PRODUCT_REFERENCE`) filled halfway with crystal-clear water.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pale-travertine entryway console (`@LOCATION_REFERENCE`) with warm morning window light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at vase midpoint, 24fps, crisp prism-light focus.

### F. Lighting
Warm crisp morning window sunlight (4900K) refracting tiny rainbow prism glints through fluted crystal.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of `@PRODUCT_REFERENCE` glowing cleanly in morning prism light on pale travertine.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers the lush white peony stem smoothly into the clear water as tiny silver air bubbles shimmer.

### H. Audio
Soft crystal-clear stem water entry splash and peaceful quiet morning hallway stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cluttered artificial plastic bouquet, cloudy green water, garbled crystal brand stickers, or distorted fingers.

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
