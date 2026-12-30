# FB-047: The Crisp Sicilian Cannolo Ricotta Pipe & Pistachio

Category: Food and Beverage Commercials
Subcategory: Italian Patisserie
Concept ID: FB-047
Target Audience: Pastry lovers and Italian bakery fans aged 18–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit marble pasticceria counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pipes fresh whipped ricotta cleanly into a blistered golden cannolo shell (`@PRODUCT_REFERENCE`) and presses both creamy ends into crushed emerald pistachios.

## Creative Objective

Show filled-to-order shell crispness and vibrant green pistachio crunch.

## Why This Concept Works

Fresh-piped cannoli dipped into emerald pistachios combine creamy, crunchy, and colorful cues.

## Visual Hook

Whipped snow-white ricotta pipes smoothly into a blistered golden cannolo shell—then dips cleanly into vibrant emerald Bronte pistachios.

## Required References

- `@PERSON_REFERENCE`: Pastry chef's hands (`@PERSON_REFERENCE`) wearing a clean white apron cuff.
- `@PRODUCT_REFERENCE`: Blistered crisp golden-fried Sicilian cannolo pastry shell (`@PRODUCT_REFERENCE`) piped fresh to order with whipped sweet sheep-milk ricotta and dipped in crushed emerald pistachios.
- `@LOCATION_REFERENCE`: Sunlit marble Italian pasticceria counter (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pastry chef's hands (`@PERSON_REFERENCE`) wearing a clean white apron cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit marble Italian pasticceria counter (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Blistered crisp golden-fried Sicilian cannolo pastry shell (`@PRODUCT_REFERENCE`) piped fresh to order with whipped sweet sheep-milk ricotta and dipped in crushed emerald pistachios)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` pipes snowy-white ricotta smoothly into the open golden shell of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` dips the creamy end cleanly into crushed green pistachios and sets it onto parchment.

## Main Production Prompt

### A. Video Objective
Show filled-to-order shell crispness and vibrant green pistachio crunch.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Pastry chef's hands (`@PERSON_REFERENCE`) wearing a clean white apron cuff preparing/serving Blistered crisp golden-fried Sicilian cannolo pastry shell (`@PRODUCT_REFERENCE`) piped fresh to order with whipped sweet sheep-milk ricotta and dipped in crushed emerald pistachios.

### D. Environment, Physical Geography & Prop Continuity
Sunlit marble Italian pasticceria counter (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at counter height, 24fps.

### F. Lighting
Warm crisp morning window light (4800K) catching blistered pastry bubbles and green pistachios.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` pipes snowy-white ricotta smoothly into the open golden shell of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` dips the creamy end cleanly into crushed green pistachios and sets it onto parchment.

### H. Audio
Soft delicate pastry shell tap, quiet piping squeeze, and serene morning bakery stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soggy collapsed pale shell, messy splattered cream, garbled bakery boxes, or distorted fingers.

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
