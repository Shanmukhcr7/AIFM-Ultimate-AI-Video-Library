# LB-083: The Hand-Blown Smoked Crystal Bedside Carafe

Category: Luxury Brand Commercials
Subcategory: Luxury Glassware & Living
Concept ID: LB-083
Target Audience: Design minimalists and boutique hospitality buyers aged 25–58
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit travertine nightstand (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts the nested smoked-crystal tumbler off its matching hand-blown carafe (`@PRODUCT_REFERENCE`) and pours a crisp morning glass of water.

## Creative Objective

Show whisper-thin mouth-blown crystal elegance in an everyday morning ritual.

## Why This Concept Works

Nested smoked-crystal bedside carafes are a beloved minimalist hospitality signature.

## Visual Hook

Morning sunbeams refract through smoked optical crystal as fingertips lift a nested tumbler lid and pour cool clear water.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a soft ivory linen sleeve.
- `@PRODUCT_REFERENCE`: Featherweight hand-blown smoked-grey optical crystal bedside water carafe (`@PRODUCT_REFERENCE`) with nested matching tumbler lid.
- `@LOCATION_REFERENCE`: Sunlit minimalist travertine hotel nightstand (`@LOCATION_REFERENCE`) beside crisp white linen.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a soft ivory linen sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist travertine hotel nightstand (`@LOCATION_REFERENCE`) beside crisp white linen)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Featherweight hand-blown smoked-grey optical crystal bedside water carafe (`@PRODUCT_REFERENCE`) with nested matching tumbler lid)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts the nested smoked-crystal tumbler cleanly off the neck of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, cool clear water pours smoothly into the thin crystal tumbler catching soft golden refraction.

## Main Production Prompt

### A. Video Objective
Show whisper-thin mouth-blown crystal elegance in an everyday morning ritual.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a soft ivory linen sleeve interacting gracefully with Featherweight hand-blown smoked-grey optical crystal bedside water carafe (`@PRODUCT_REFERENCE`) with nested matching tumbler lid.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist travertine hotel nightstand (`@LOCATION_REFERENCE`) beside crisp white linen. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at nightstand height, 24fps.

### F. Lighting
Warm crisp morning bedroom sunbeams (4700K) refracting softly through smoked optical crystal.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts the nested smoked-crystal tumbler cleanly off the neck of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, cool clear water pours smoothly into the thin crystal tumbler catching soft golden refraction.

### H. Audio
Crisp whisper-thin crystal glass clink, refreshing water pour, and peaceful morning room stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick clumsy bar glasses, garbled brand stickers, spilled water puddles, or distorted fingers.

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
- **Duration:** 8 seconds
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
