# LB-092: The Hand-Guided Silk Thread Monogram Embroidery

Category: Luxury Brand Commercials
Subcategory: Bespoke Textiles & Personalization
Concept ID: LB-092
Target Audience: Luxury gifting & bridal trousseau buyers aged 24–60
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit monogramming atelier (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` draws a slender needle trailing champagne-gold silk thread cleanly through taut ivory cashmere (`@PRODUCT_REFERENCE`), completing a delicate satin-stitch curve.

## Creative Objective

Showcase intimate bespoke hand-embroidery personalization.

## Why This Concept Works

Watching real hand-guided silk thread glide through cashmere communicates bespoke care immediately.

## Visual Hook

Extreme macro of a fine steel embroidery needle drawing lustrous champagne-gold silk thread smoothly through cloud-soft ivory cashmere.

## Required References

- `@PERSON_REFERENCE`: Embroiderer's hands (`@PERSON_REFERENCE`) wearing crisp white cotton sleeves.
- `@PRODUCT_REFERENCE`: Soft ivory pure cashmere blanket corner (`@PRODUCT_REFERENCE`) stretched taut in a wooden beech embroidery hoop as fine champagne-gold silk thread forms clean satin stitches.
- `@LOCATION_REFERENCE`: Sunlit Parisian bespoke linen & monogramming atelier (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Embroiderer's hands (`@PERSON_REFERENCE`) wearing crisp white cotton sleeves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Parisian bespoke linen & monogramming atelier (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Soft ivory pure cashmere blanket corner (`@PRODUCT_REFERENCE`) stretched taut in a wooden beech embroidery hoop as fine champagne-gold silk thread forms clean satin stitches)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro as `@PERSON_REFERENCE` pushes the fine needle smoothly upward through taut ivory cashmere inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the champagne-gold silk thread gently taut, laying down one gleaming satin stitch.

## Main Production Prompt

### A. Video Objective
Showcase intimate bespoke hand-embroidery personalization.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Embroiderer's hands (`@PERSON_REFERENCE`) wearing crisp white cotton sleeves interacting gracefully with Soft ivory pure cashmere blanket corner (`@PRODUCT_REFERENCE`) stretched taut in a wooden beech embroidery hoop as fine champagne-gold silk thread forms clean satin stitches.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Parisian bespoke linen & monogramming atelier (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked above the wooden embroidery hoop, 24fps.

### F. Lighting
Warm crisp morning atelier sunlight (4900K) catching lustrous gold silk thread and ivory cashmere.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro as `@PERSON_REFERENCE` pushes the fine needle smoothly upward through taut ivory cashmere inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the champagne-gold silk thread gently taut, laying down one gleaming satin stitch.

### H. Audio
Soft delicate silk-thread pull through cashmere wool and serene quiet atelier stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid noisy industrial multi-head factory embroidery machine, garbled messy tangled letters, or distorted fingers.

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
