# FB-061: The Alphonso Mango Lassi Saffron-Pistachio Crown

Category: Food and Beverage Commercials
Subcategory: Spiced Tea & Regional Beverages
Concept ID: FB-061
Target Audience: Foodies and summer beverage fans aged 18–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit limestone counter (`@LOCATION_REFERENCE`), thick golden Alphonso mango lassi (`@PRODUCT_REFERENCE`) pours smoothly, followed by `@PERSON_REFERENCE` sprinkling saffron and pistachios on top.

## Creative Objective

Highlight lush creamy summer texture and jewel-toned garnish contrast.

## Why This Concept Works

Saffron + pistachio falling onto thick golden mango lassi pops brilliantly on mobile screens.

## Visual Hook

Thick velvety Alphonso mango lassi swirls into a chilled glass—crowned with crimson saffron threads and crushed emerald pistachios.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) gently sprinkling crushed green pistachios and saffron strands.
- `@PRODUCT_REFERENCE`: Chilled thick golden Alphonso mango lassi (`@PRODUCT_REFERENCE`) in a hammered copper-rimmed glass topped with saffron and pistachio.
- `@LOCATION_REFERENCE`: Warm sunlit limestone summer kitchen counter (`@LOCATION_REFERENCE`) with fresh ripe mangoes.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) gently sprinkling crushed green pistachios and saffron strands)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit limestone summer kitchen counter (`@LOCATION_REFERENCE`) with fresh ripe mangoes)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Chilled thick golden Alphonso mango lassi (`@PRODUCT_REFERENCE`) in a hammered copper-rimmed glass topped with saffron and pistachio)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of thick golden mango lassi (`@PRODUCT_REFERENCE`) swirling smoothly to the glass rim.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pinches crimson saffron strands and crushed green pistachios delicately onto the creamy crown.

## Main Production Prompt

### A. Video Objective
Highlight lush creamy summer texture and jewel-toned garnish contrast.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) gently sprinkling crushed green pistachios and saffron strands preparing/serving Chilled thick golden Alphonso mango lassi (`@PRODUCT_REFERENCE`) in a hammered copper-rimmed glass topped with saffron and pistachio.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit limestone summer kitchen counter (`@LOCATION_REFERENCE`) with fresh ripe mangoes. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at glass height, 24fps.

### F. Lighting
Bright 4800K summer window light catching glossy mango swirls and condensation beads.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of thick golden mango lassi (`@PRODUCT_REFERENCE`) swirling smoothly to the glass rim.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pinches crimson saffron strands and crushed green pistachios delicately onto the creamy crown.

### H. Audio
Thick velvety smoothie pour and soft quiet kitchen breeze. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid watery orange juice separation, plastic straws, garbled jars, or distorted fingers.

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
