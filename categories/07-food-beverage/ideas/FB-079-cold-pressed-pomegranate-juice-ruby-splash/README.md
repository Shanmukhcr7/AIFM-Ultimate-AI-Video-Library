# FB-079: The Cold-Pressed Ruby Pomegranate Glass Pour & Aril Sparkle

Category: Food and Beverage Commercials
Subcategory: Juices & Wellness Drinks
Concept ID: FB-079
Target Audience: Health-conscious beverage buyers aged 20–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit white stone counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours luminous ruby cold-pressed pomegranate juice into a faceted crystal glass (`@PRODUCT_REFERENCE`) beside fresh arils.

## Creative Objective

Highlight pure antioxidant ruby brilliance and fresh cold-pressed clarity.

## Why This Concept Works

Backlit ruby liquid refraction looks clean, pure, and naturally luxurious.

## Visual Hook

Jewel-deep ruby pomegranate juice pours cleanly into faceted crystal—glowing like liquid garnet in morning sun.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) pouring from a clear glass juice carafe.
- `@PRODUCT_REFERENCE`: Crystal-clear faceted glass (`@PRODUCT_REFERENCE`) filling with luminous deep ruby cold-pressed pomegranate juice beside fresh halved pomegranates.
- `@LOCATION_REFERENCE`: Bright sunlit white stone kitchen counter (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) pouring from a clear glass juice carafe)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit white stone kitchen counter (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crystal-clear faceted glass (`@PRODUCT_REFERENCE`) filling with luminous deep ruby cold-pressed pomegranate juice beside fresh halved pomegranates)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of empty faceted crystal glass beside glistening ruby pomegranate halves.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours a clean luminous ruby stream filling `@PRODUCT_REFERENCE` smoothly.

## Main Production Prompt

### A. Video Objective
Highlight pure antioxidant ruby brilliance and fresh cold-pressed clarity.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) pouring from a clear glass juice carafe preparing/serving Crystal-clear faceted glass (`@PRODUCT_REFERENCE`) filling with luminous deep ruby cold-pressed pomegranate juice beside fresh halved pomegranates.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit white stone kitchen counter (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at glass height, 24fps.

### F. Lighting
Crisp 5000K morning backlight glowing through translucent ruby liquid.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of empty faceted crystal glass beside glistening ruby pomegranate halves.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours a clean luminous ruby stream filling `@PRODUCT_REFERENCE` smoothly.

### H. Audio
Crisp refreshing glass pour stream in bright quiet morning. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid murky brown sludge, plastic jugs, garbled brand labels, or distorted fingers.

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

- **Formula:** `[CHARACTER/DISH SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking appetizing food texture, crust/liquid viscosity, and tableware geometry before video generation prevents morphing artifacts.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth tabletop slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the food/character and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal menu variations for instant visual consistency.
- Add menu typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form culinary ASMR & specialty food commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
