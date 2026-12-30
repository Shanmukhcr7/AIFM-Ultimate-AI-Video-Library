# LB-035: The Hand-Varnished Cremonese Violin Scroll Macro

Category: Luxury Brand Commercials
Subcategory: Heirloom Instruments & Craft
Concept ID: LB-035
Target Audience: Classical musicians, patrons, and fine-craft connoisseurs aged 28–65
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit Cremona-inspired luthier workshop (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tilts a hand-varnished flamed-maple violin (`@PRODUCT_REFERENCE`) gently toward window sunbeams, revealing luminous 3D chatoyance in the carved back.

## Creative Objective

Celebrate centuries-old acoustic woodworking and luminous oil-varnish chatoyance.

## Why This Concept Works

Tilting flamed maple in warm sunlight reveals shimmering 3D wood grain that feels alive.

## Visual Hook

Warm afternoon light ignites deep tiger-flame maple stripes beneath hand-rubbed amber oil varnish on a master luthier's violin.

## Required References

- `@PERSON_REFERENCE`: Master luthier's hands (`@PERSON_REFERENCE`) wearing a clean rolled linen shirt sleeve.
- `@PRODUCT_REFERENCE`: Hand-carved Cremonese flamed-maple & spruce concert violin (`@PRODUCT_REFERENCE`) glowing with warm amber oil varnish and sculpted scroll.
- `@LOCATION_REFERENCE`: Sunlit historic wooden luthier's workshop (`@LOCATION_REFERENCE`) with hand-gouges hanging softly behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Master luthier's hands (`@PERSON_REFERENCE`) wearing a clean rolled linen shirt sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit historic wooden luthier's workshop (`@LOCATION_REFERENCE`) with hand-gouges hanging softly behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-carved Cremonese flamed-maple & spruce concert violin (`@PRODUCT_REFERENCE`) glowing with warm amber oil varnish and sculpted scroll)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` gently by the ebony neck toward warm window light.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts the flamed-maple back slightly, sweeping shimmering golden tiger-flame stripes across the wood.

## Main Production Prompt

### A. Video Objective
Celebrate centuries-old acoustic woodworking and luminous oil-varnish chatoyance.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Master luthier's hands (`@PERSON_REFERENCE`) wearing a clean rolled linen shirt sleeve interacting gracefully with Hand-carved Cremonese flamed-maple & spruce concert violin (`@PRODUCT_REFERENCE`) glowing with warm amber oil varnish and sculpted scroll.

### D. Environment, Physical Geography & Prop Continuity
Sunlit historic wooden luthier's workshop (`@LOCATION_REFERENCE`) with hand-gouges hanging softly behind. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime tracking the tilted flamed-maple back and scroll, 24fps.

### F. Lighting
Warm 4300K afternoon window sunbeams grazing hand-rubbed amber oil varnish.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` gently by the ebony neck toward warm window light.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts the flamed-maple back slightly, sweeping shimmering golden tiger-flame stripes across the wood.

### H. Audio
Soft warm wood-and-varnish resonance brush and serene quiet workshop stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid glossy plastic factory-orange lacquer, broken strings, extra tuning pegs, or distorted fingers.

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
