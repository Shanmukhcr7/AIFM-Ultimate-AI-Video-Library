# LB-015: The Vintage Brut Champagne Pour Into Hand-Cut Flute

Category: Luxury Brand Commercials
Subcategory: Fine Wine & Hospitality
Concept ID: LB-015
Target Audience: Fine wine collectors and celebratory luxury buyers aged 28–62
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a golden-hour vineyard chateau terrace (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tilts a chilled dark-emerald bottle (`@PRODUCT_REFERENCE`) smoothly to pour sparkling golden vintage champagne into a slender crystal tulip glass.

## Creative Objective

Show delicate micro-effervescence and unhurried sommelier precision.

## Why This Concept Works

Backlit fine champagne micro-bubbles rising in golden vineyard light create effortless celebration.

## Visual Hook

Chilled golden vintage champagne cascades gently down the side of a slender crystal tulip glass as thousands of micro-bubbles rise in sunset light.

## Required References

- `@PERSON_REFERENCE`: Sommelier's gloved hand (`@PERSON_REFERENCE`) wearing a crisp white cotton waiter sleeve cuff.
- `@PRODUCT_REFERENCE`: Chilled dark-emerald glass vintage champagne bottle (`@PRODUCT_REFERENCE`, clean unmarked gold-foil neck) pouring delicate fine effervescent bubbles into a slender hand-blown crystal tulip glass.
- `@LOCATION_REFERENCE`: Sunlit limestone vineyard chateau terrace at golden sunset (`@LOCATION_REFERENCE`) overlooking soft rolling vines.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Sommelier's gloved hand (`@PERSON_REFERENCE`) wearing a crisp white cotton waiter sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit limestone vineyard chateau terrace at golden sunset (`@LOCATION_REFERENCE`) overlooking soft rolling vines)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Chilled dark-emerald glass vintage champagne bottle (`@PRODUCT_REFERENCE`, clean unmarked gold-foil neck) pouring delicate fine effervescent bubbles into a slender hand-blown crystal tulip glass)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` pours a calm, steady golden stream from `@PRODUCT_REFERENCE` down the inner crystal rim.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the delicate white mousse foam settles cleanly as fine golden pearl bubbles stream steadily upward.

## Main Production Prompt

### A. Video Objective
Show delicate micro-effervescence and unhurried sommelier precision.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Sommelier's gloved hand (`@PERSON_REFERENCE`) wearing a crisp white cotton waiter sleeve cuff interacting gracefully with Chilled dark-emerald glass vintage champagne bottle (`@PRODUCT_REFERENCE`, clean unmarked gold-foil neck) pouring delicate fine effervescent bubbles into a slender hand-blown crystal tulip glass.

### D. Environment, Physical Geography & Prop Continuity
Sunlit limestone vineyard chateau terrace at golden sunset (`@LOCATION_REFERENCE`) overlooking soft rolling vines. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked on the slender crystal tulip glass, 24fps.

### F. Lighting
Warm 3900K golden sunset backlighting crisp rising golden micro-bubbles.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` pours a calm, steady golden stream from `@PRODUCT_REFERENCE` down the inner crystal rim.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the delicate white mousse foam settles cleanly as fine golden pearl bubbles stream steadily upward.

### H. Audio
Crisp delicate sparkling effervescence fizz, gentle glass pour, and serene evening vineyard breeze. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid violent overflowing foam eruption, garbled fake bottle label text, plastic cups, or distorted fingers.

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
