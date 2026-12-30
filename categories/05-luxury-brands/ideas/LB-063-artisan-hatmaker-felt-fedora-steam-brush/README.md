# LB-063: The Hand-Blocked Beaver-Felt Hat Steam & Crown Shape

Category: Luxury Brand Commercials
Subcategory: Heritage Millinery & Bespoke
Concept ID: LB-063
Target Audience: Bespoke menswear/womenswear collectors aged 26–65
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit millinery atelier (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sweeps a soft horsehair hat brush smoothly clockwise around a steamed charcoal beaver-felt fedora (`@PRODUCT_REFERENCE`) resting on a carved limewood block.

## Creative Objective

Showcase velvety pure beaver-felt nap and centuries-old wooden hat-blocking craft.

## Why This Concept Works

Soft steam + circular horsehair brushing over velvety felt delivers irresistible craft ASMR.

## Visual Hook

Delicate warm steam curls softly around a carved wooden hat block as a master hatter's horsehair brush smooths velvety charcoal beaver felt.

## Required References

- `@PERSON_REFERENCE`: Master hatter's hands (`@PERSON_REFERENCE`) wearing a clean dark wool vest cuff.
- `@PRODUCT_REFERENCE`: Velvety charcoal pure beaver-felt wide-brim fedora (`@PRODUCT_REFERENCE`) resting on a carved antique limewood hat block with grosgrain ribbon band.
- `@LOCATION_REFERENCE`: Sunlit heritage bespoke millinery workshop (`@LOCATION_REFERENCE`) with wooden hat blocks stacked behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Master hatter's hands (`@PERSON_REFERENCE`) wearing a clean dark wool vest cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit heritage bespoke millinery workshop (`@LOCATION_REFERENCE`) with wooden hat blocks stacked behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Velvety charcoal pure beaver-felt wide-brim fedora (`@PRODUCT_REFERENCE`) resting on a carved antique limewood hat block with grosgrain ribbon band)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of warm steam drifting gently across the charcoal crown and grosgrain ribbon of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a wooden-backed horsehair brush smoothly around the brim in one fluid circular stroke.

## Main Production Prompt

### A. Video Objective
Showcase velvety pure beaver-felt nap and centuries-old wooden hat-blocking craft.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Master hatter's hands (`@PERSON_REFERENCE`) wearing a clean dark wool vest cuff interacting gracefully with Velvety charcoal pure beaver-felt wide-brim fedora (`@PRODUCT_REFERENCE`) resting on a carved antique limewood hat block with grosgrain ribbon band.

### D. Environment, Physical Geography & Prop Continuity
Sunlit heritage bespoke millinery workshop (`@LOCATION_REFERENCE`) with wooden hat blocks stacked behind. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at hat-brim height, 24fps.

### F. Lighting
Warm 4600K morning atelier sunbeams backlighting delicate steam wisps and velvety felt nap.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of warm steam drifting gently across the charcoal crown and grosgrain ribbon of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a wooden-backed horsehair brush smoothly around the brim in one fluid circular stroke.

### H. Audio
Soft rhythmic horsehair brush-on-felt whisper, faint steam kettle hush, and quiet workshop stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid floppy cheap wool-blend costume hat, garbled inside sweatband lettering, extra brushes, or distorted fingers.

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
