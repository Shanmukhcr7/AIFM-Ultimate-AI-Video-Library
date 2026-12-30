# LB-027: The Hand-Hammered Pewter Champagne Cooler Terrace

Category: Luxury Brand Commercials
Subcategory: Luxury Entertaining & Barware
Concept ID: LB-027
Target Audience: Hospitality curators and luxury home hosts aged 28–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a golden late-afternoon limestone terrace (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rotates and lifts a chilled emerald bottle cleanly out of a hand-hammered satin-pewter cooler (`@PRODUCT_REFERENCE`) beaded with cool condensation.

## Creative Objective

Show artisanal hammered-pewter luster and effortless golden-hour hosting poise.

## Why This Concept Works

Beaded condensation on satin pewter paired with sparkling ice evokes instant celebratory refinement.

## Visual Hook

Fingertips lift a chilled emerald bottle smoothly from hand-hammered satin pewter packed with sparkling crushed ice.

## Required References

- `@PERSON_REFERENCE`: Host's hand (`@PERSON_REFERENCE`) wearing a crisp white linen blazer cuff.
- `@PRODUCT_REFERENCE`: Hand-hammered satin-pewter architectural champagne bucket (`@PRODUCT_REFERENCE`) filled with sparkling crushed ice and a chilled dark-emerald bottle.
- `@LOCATION_REFERENCE`: Sunlit limestone rooftop terrace table at late afternoon (`@LOCATION_REFERENCE`) overlooking soft golden city rooftops.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hand (`@PERSON_REFERENCE`) wearing a crisp white linen blazer cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit limestone rooftop terrace table at late afternoon (`@LOCATION_REFERENCE`) overlooking soft golden city rooftops)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-hammered satin-pewter architectural champagne bucket (`@PRODUCT_REFERENCE`) filled with sparkling crushed ice and a chilled dark-emerald bottle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of cool condensation beads and hammered pewter facets on `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the frosted emerald bottle cleanly upward from the shifting crushed ice.

## Main Production Prompt

### A. Video Objective
Show artisanal hammered-pewter luster and effortless golden-hour hosting poise.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Host's hand (`@PERSON_REFERENCE`) wearing a crisp white linen blazer cuff interacting gracefully with Hand-hammered satin-pewter architectural champagne bucket (`@PRODUCT_REFERENCE`) filled with sparkling crushed ice and a chilled dark-emerald bottle.

### D. Environment, Physical Geography & Prop Continuity
Sunlit limestone rooftop terrace table at late afternoon (`@LOCATION_REFERENCE`) overlooking soft golden city rooftops. Fixed spatial positions throughout.

### E. Cinematography
85mm macro-to-medium prime at tabletop height, 24fps.

### F. Lighting
Warm 4300K late-afternoon sunlight sparkling on wet crushed ice and hammered pewter dimples.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of cool condensation beads and hammered pewter facets on `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the frosted emerald bottle cleanly upward from the shifting crushed ice.

### H. Audio
Crisp shifting crushed ice crunch, wet glass bottle lift, and gentle golden-hour rooftop breeze. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic ice bucket, garbled wine label text, dripping messy puddles, or distorted fingers.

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
