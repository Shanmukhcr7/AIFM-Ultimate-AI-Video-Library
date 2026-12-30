# FB-018: The Charcoal-Seared Chicken Satay Peanut Dip

Category: Food and Beverage Commercials
Subcategory: Savory Street Grill & Skewers
Concept ID: FB-018
Target Audience: Street-food & grill enthusiasts aged 18–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm evening dining table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts one charred golden turmeric satay skewer (`@PRODUCT_REFERENCE`) and swirls it generously through a stoneware bowl of rich glossy peanut sauce.

## Creative Objective

Make smoky street-grill caramelization and rich nutty sauce coating irresistible.

## Why This Concept Works

Skewer-into-sauce dip macros consistently drive high mouth-watering engagement.

## Visual Hook

Macro close-up of a sizzling caramelized bamboo satay skewer plunging deeply into velvety roasted peanut-chili sauce.

## Required References

- `@PERSON_REFERENCE`: Diner's hand (`@PERSON_REFERENCE`) with natural skin texture in warm evening market light.
- `@PRODUCT_REFERENCE`: Caramelized turmeric-marinated bamboo-skewer chicken satay (`@PRODUCT_REFERENCE`) gleaming with blistered char marks dipped generously into rich roasted peanut sauce.
- `@LOCATION_REFERENCE`: Warm evening open-air teak street dining table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diner's hand (`@PERSON_REFERENCE`) with natural skin texture in warm evening market light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening open-air teak street dining table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Caramelized turmeric-marinated bamboo-skewer chicken satay (`@PRODUCT_REFERENCE`) gleaming with blistered char marks dipped generously into rich roasted peanut sauce)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts a smoky caramelized skewer of `@PRODUCT_REFERENCE` toward the peanut sauce bowl.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the golden skewer dips smoothly into the rich nutty sauce and lifts cleanly coated.

## Main Production Prompt

### A. Video Objective
Make smoky street-grill caramelization and rich nutty sauce coating irresistible.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Diner's hand (`@PERSON_REFERENCE`) with natural skin texture in warm evening market light preparing/serving Caramelized turmeric-marinated bamboo-skewer chicken satay (`@PRODUCT_REFERENCE`) gleaming with blistered char marks dipped generously into rich roasted peanut sauce.

### D. Environment, Physical Geography & Prop Continuity
Warm evening open-air teak street dining table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bowl-rim height, 24fps.

### F. Lighting
Warm 3400K evening market lantern light catching caramelized grill blisters and glossy peanut sauce.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts a smoky caramelized skewer of `@PRODUCT_REFERENCE` toward the peanut sauce bowl.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the golden skewer dips smoothly into the rich nutty sauce and lifts cleanly coated.

### H. Audio
Soft sizzling grill warmth in background and subtle quiet evening street dining ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt black charcoal ash chunks, watery pale soup, plastic forks, or distorted fingers.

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
