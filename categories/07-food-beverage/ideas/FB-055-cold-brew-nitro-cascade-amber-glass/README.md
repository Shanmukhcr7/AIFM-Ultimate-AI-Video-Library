# FB-055: The Velvet Nitro Cold Brew Amber Cascade

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee & Tea
Concept ID: FB-055
Target Audience: Specialty coffee drinkers aged 20–45
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a dark brushed basalt counter (`@LOCATION_REFERENCE`), a freshly poured tulip glass of nitro cold brew (`@PRODUCT_REFERENCE`) cascades downward in velvet amber-brown waves.

## Creative Objective

Show the hypnotic downward nitro surge and creamy stout-like head formation.

## Why This Concept Works

Nitro cascade physics are visually mesmerizing without needing any human actor.

## Visual Hook

Millions of micro-bubbles surge downward inside a tulip glass—settling slowly into a creamy caramel crema crown.

## Required References

- `@PRODUCT_REFERENCE`: Clear tulip pint glass (`@PRODUCT_REFERENCE`) filled with cascading nitrogen-infused dark cold brew settling into a thick tan crema head.
- `@LOCATION_REFERENCE`: Dark brushed basalt coffee bar counter (`@LOCATION_REFERENCE`) lit by crisp side beam.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (food/beverage texture-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark brushed basalt coffee bar counter (`@LOCATION_REFERENCE`) lit by crisp side beam)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clear tulip pint glass (`@PRODUCT_REFERENCE`) filled with cascading nitrogen-infused dark cold brew settling into a thick tan crema head)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 100mm macro shot of `@PRODUCT_REFERENCE` swirling rapidly with amber-tan nitrogen micro-bubbles.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the cascade settles cleanly from bottom to top, forming a sharp velvety ivory-tan crema collar.

## Main Production Prompt

### A. Video Objective
Show the hypnotic downward nitro surge and creamy stout-like head formation.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Clear tulip pint glass (`@PRODUCT_REFERENCE`) filled with cascading nitrogen-infused dark cold brew settling into a thick tan crema head.

### D. Environment, Physical Geography & Prop Continuity
Dark brushed basalt coffee bar counter (`@LOCATION_REFERENCE`) lit by crisp side beam. Fixed spatial positions throughout.

### E. Cinematography
100mm macro prime locked straight-on at glass belly, 24fps.

### F. Lighting
Crisp 4800K side-backlight illuminating swirling caramel micro-bubbles through dark coffee.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 100mm macro shot of `@PRODUCT_REFERENCE` swirling rapidly with amber-tan nitrogen micro-bubbles.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the cascade settles cleanly from bottom to top, forming a sharp velvety ivory-tan crema collar.

### H. Audio
Delicate micro-bubble effervescence hiss in quiet café air. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant soda bubbles, foggy dirty glass fingerprints, plastic cups, or flickering light.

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
