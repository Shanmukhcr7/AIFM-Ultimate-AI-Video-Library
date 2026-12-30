# LB-024: The 18k Gold & Black Onyx Cufflink Velvet Tray

Category: Luxury Brand Commercials
Subcategory: Men's Fine Accessories
Concept ID: LB-024
Target Audience: Grooms, black-tie collectors, and luxury gift buyers aged 26–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit walnut dressing console (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts one octagonal 18k gold and black onyx cufflink (`@PRODUCT_REFERENCE`) from a suede valet tray and locks it cleanly through a crisp white French cuff.

## Creative Objective

Highlight architectural fine-jewelry geometry for menswear.

## Why This Concept Works

Octagonal gold + black onyx against crisp white cotton cuff exudes timeless black-tie authority.

## Visual Hook

Fingertips lift an octagonal 18k gold and mirror-black onyx cufflink from dark suede and toggle it smoothly through a crisp French cuff.

## Required References

- `@PERSON_REFERENCE`: Gentleman's fingers (`@PERSON_REFERENCE`) wearing a crisp white French-cuff poplin shirt.
- `@PRODUCT_REFERENCE`: Pair of architectural octagonal 18k brushed-yellow-gold & polished black onyx cufflinks (`@PRODUCT_REFERENCE`) resting in a dark walnut suede valet box.
- `@LOCATION_REFERENCE`: Sunlit walnut dressing console (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gentleman's fingers (`@PERSON_REFERENCE`) wearing a crisp white French-cuff poplin shirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit walnut dressing console (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pair of architectural octagonal 18k brushed-yellow-gold & polished black onyx cufflinks (`@PRODUCT_REFERENCE`) resting in a dark walnut suede valet box)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` cleanly out of the dark suede valet tray.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` threads `@PRODUCT_REFERENCE` smoothly through the crisp white French cuff and flips the gold toggle bar flush.

## Main Production Prompt

### A. Video Objective
Highlight architectural fine-jewelry geometry for menswear.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Gentleman's fingers (`@PERSON_REFERENCE`) wearing a crisp white French-cuff poplin shirt interacting gracefully with Pair of architectural octagonal 18k brushed-yellow-gold & polished black onyx cufflinks (`@PRODUCT_REFERENCE`) resting in a dark walnut suede valet box.

### D. Environment, Physical Geography & Prop Continuity
Sunlit walnut dressing console (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime transitioning from suede valet tray to crisp white cuff, 24fps.

### F. Lighting
Warm crisp morning window light (4800K) catching mirror-black onyx and brushed 18k gold bevels.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` cleanly out of the dark suede valet tray.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` threads `@PRODUCT_REFERENCE` smoothly through the crisp white French cuff and flips the gold toggle bar flush.

### H. Audio
Soft suede lift brush, crisp tiny gold toggle click, and quiet morning dressing-room stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny cheap chrome cufflinks, garbled box lid lettering, extra cufflinks, or distorted fingers.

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
