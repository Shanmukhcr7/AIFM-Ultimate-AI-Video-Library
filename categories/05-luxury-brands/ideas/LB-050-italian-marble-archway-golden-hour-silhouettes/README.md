# LB-050: The Bespoke Atelier Marble Colonnade Golden Hour

Category: Luxury Brand Commercials
Subcategory: Maison Brand Cinema
Concept ID: LB-050
Target Audience: Global luxury connoisseurs and fashion/design patrons aged 25–65
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking unhurriedly down a grand sunlit travertine colonnade (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` carries a structured espresso box-calfskin tote (`@PRODUCT_REFERENCE`) beneath tall golden arches, embodying effortless timeless luxury.

## Creative Objective

Unite architecture, tailored cashmere, and heritage leather into a calm brand-anthem film.

## Why This Concept Works

Golden-hour architectural colonnade walks deliver timeless European luxury prestige with zero spoken words.

## Visual Hook

Long golden sunset shadows stretch endlessly across travertine colonnades as effortless camel cashmere and espresso leather glide calmly through.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing an understated camel cashmere coat carrying a structured espresso box-calfskin tote.
- `@PRODUCT_REFERENCE`: Monolithic sunlit Italian travertine & limestone heritage maison colonnade (`@PRODUCT_REFERENCE`) framing timeless tailored cashmere and structured leathercraft.
- `@LOCATION_REFERENCE`: Grand European travertine colonnade arcade at golden sunset (`@LOCATION_REFERENCE`) casting long warm architectural shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing an understated camel cashmere coat carrying a structured espresso box-calfskin tote)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Grand European travertine colonnade arcade at golden sunset (`@LOCATION_REFERENCE`) casting long warm architectural shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Monolithic sunlit Italian travertine & limestone heritage maison colonnade (`@PRODUCT_REFERENCE`) framing timeless tailored cashmere and structured leathercraft)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 35mm architectural tracking shot as `@PERSON_REFERENCE` walks calmly forward through tall golden colonnade sunbeams.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently beside a sunlit pillar, resting one hand calmly on her structured espresso leather tote.

## Main Production Prompt

### A. Video Objective
Unite architecture, tailored cashmere, and heritage leather into a calm brand-anthem film.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing an understated camel cashmere coat carrying a structured espresso box-calfskin tote interacting gracefully with Monolithic sunlit Italian travertine & limestone heritage maison colonnade (`@PRODUCT_REFERENCE`) framing timeless tailored cashmere and structured leathercraft.

### D. Environment, Physical Geography & Prop Continuity
Grand European travertine colonnade arcade at golden sunset (`@LOCATION_REFERENCE`) casting long warm architectural shadows. Fixed spatial positions throughout.

### E. Cinematography
35mm stabilized gimbal gliding smoothly backward down the colonnade center, 24fps.

### F. Lighting
Rich 3900K golden sunset beams slicing diagonally through tall travertine arches.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 35mm architectural tracking shot as `@PERSON_REFERENCE` walks calmly forward through tall golden colonnade sunbeams.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently beside a sunlit pillar, resting one hand calmly on her structured espresso leather tote.

### H. Audio
Crisp subtle leather-heel steps echoing softly beneath high stone arches and serene evening city breeze. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crowded tourist background, garbled luxury storefront signage, shiny synthetic coat, or distorted face.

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
- **Duration:** 15 seconds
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
