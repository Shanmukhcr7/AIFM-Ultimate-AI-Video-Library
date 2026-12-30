# LB-005: The Hand-Built Chrome Lever Espresso Pull Atelier

Category: Luxury Brand Commercials
Subcategory: Bespoke Home Appliances & Craft
Concept ID: LB-005
Target Audience: Design connoisseurs and luxury kitchen collectors aged 28–62
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit Milanese marble kitchen island (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls the heavy walnut-tipped chrome spring lever of an artisanal Italian espresso machine (`@PRODUCT_REFERENCE`) smoothly downward and lets spring pressure draw a velvety shot.

## Creative Objective

Celebrate mechanical heirloom kitchen sculpture over plastic push-button pods.

## Why This Concept Works

Spring-lever espresso pulls combine mirror-chrome reflections, walnut warmth, and slow liquid crema.

## Visual Hook

Fingertips pull a heavy walnut-and-chrome spring lever smoothly downward—releasing rich hazelnut crema from mirror-polished Italian steel.

## Required References

- `@PERSON_REFERENCE`: Host's hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere sweater cuff.
- `@PRODUCT_REFERENCE`: Sculpted mirror-chrome & walnut-handled Italian spring-lever espresso machine (`@PRODUCT_REFERENCE`) mounted on dark Carrara marble.
- `@LOCATION_REFERENCE`: Sunlit Milanese architectural kitchen marble island (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere sweater cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Milanese architectural kitchen marble island (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted mirror-chrome & walnut-handled Italian spring-lever espresso machine (`@PRODUCT_REFERENCE`) mounted on dark Carrara marble)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` grips the turned walnut lever handle of `@PRODUCT_REFERENCE` and pulls it firmly downward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the chrome lever rises smoothly under spring tension as rich hazelnut espresso streams silently into a porcelain cup.

## Main Production Prompt

### A. Video Objective
Celebrate mechanical heirloom kitchen sculpture over plastic push-button pods.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Host's hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere sweater cuff interacting gracefully with Sculpted mirror-chrome & walnut-handled Italian spring-lever espresso machine (`@PRODUCT_REFERENCE`) mounted on dark Carrara marble.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Milanese architectural kitchen marble island (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at grouphead level, 24fps, crisp chrome-and-crema focus.

### F. Lighting
Warm crisp morning kitchen sunlight (4800K) sparkling on mirror-chrome boiler and walnut handle.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` grips the turned walnut lever handle of `@PRODUCT_REFERENCE` and pulls it firmly downward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the chrome lever rises smoothly under spring tension as rich hazelnut espresso streams silently into a porcelain cup.

### H. Audio
Crisp mechanical spring-lever pre-infusion hiss, rich velvety espresso drip, and quiet morning kitchen stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled pressure gauge numbers, plastic pod buttons, messy splashing coffee, or distorted fingers.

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
