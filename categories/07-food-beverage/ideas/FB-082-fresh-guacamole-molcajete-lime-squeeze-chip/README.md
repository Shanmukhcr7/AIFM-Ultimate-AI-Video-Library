# FB-082: The Tableside Molcajete Guacamole Crush & Crisp Tortilla Scoop

Category: Food and Beverage Commercials
Subcategory: Fresh Dips & Latin Craft
Concept ID: FB-082
Target Audience: Foodies and restaurant diners aged 18–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit cantina table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` squeezes fresh lime over chunky molcajete guacamole (`@PRODUCT_REFERENCE`) and scoops cleanly with a crisp tortilla chip.

## Creative Objective

Highlight vibrant fresh ingredients and crisp-creamy texture contrast.

## Why This Concept Works

Bright emerald guacamole in volcanic stone radiates immediate freshness.

## Visual Hook

Fresh lime juice mists over chunky emerald avocado in volcanic stone—before a crisp tortilla chip scoops a generous bite.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) squeezing a fresh green lime half then dipping a crisp tortilla chip.
- `@PRODUCT_REFERENCE`: Volcanic stone molcajete (`@PRODUCT_REFERENCE`) brimming with chunky emerald avocado, ruby diced tomato, white onion, and fresh cilantro.
- `@LOCATION_REFERENCE`: Sunlit terracotta cantina table (`@LOCATION_REFERENCE`) in warm afternoon glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) squeezing a fresh green lime half then dipping a crisp tortilla chip)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit terracotta cantina table (`@LOCATION_REFERENCE`) in warm afternoon glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Volcanic stone molcajete (`@PRODUCT_REFERENCE`) brimming with chunky emerald avocado, ruby diced tomato, white onion, and fresh cilantro)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` squeezes fresh lime droplets over chunky guacamole inside `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a golden crisp tortilla chip scoops cleanly through chunky avocado, tomato, and cilantro.

## Main Production Prompt

### A. Video Objective
Highlight vibrant fresh ingredients and crisp-creamy texture contrast.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) squeezing a fresh green lime half then dipping a crisp tortilla chip preparing/serving Volcanic stone molcajete (`@PRODUCT_REFERENCE`) brimming with chunky emerald avocado, ruby diced tomato, white onion, and fresh cilantro.

### D. Environment, Physical Geography & Prop Continuity
Sunlit terracotta cantina table (`@LOCATION_REFERENCE`) in warm afternoon glow. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at molcajete rim height, 24fps.

### F. Lighting
Warm 4600K afternoon sunbeams highlighting lime mist and fresh emerald avocado.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` squeezes fresh lime droplets over chunky guacamole inside `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a golden crisp tortilla chip scoops cleanly through chunky avocado, tomato, and cilantro.

### H. Audio
Bright lime squeeze and crisp tortilla chip crunch. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid brown oxidized paste, watery mush, plastic bowls, or distorted fingers.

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
