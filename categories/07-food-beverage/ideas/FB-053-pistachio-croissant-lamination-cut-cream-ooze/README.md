# FB-053: The Flaky Pistachio Croissant Cut & Emerald Cream Reveal

Category: Food and Beverage Commercials
Subcategory: Artisan Bakery & Pastry
Concept ID: FB-053
Target Audience: Pastry lovers and café dessert buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a pale limestone counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slices a golden pistachio croissant (`@PRODUCT_REFERENCE`) cleanly in half, exposing honeycomb lamination and silky green cream.

## Creative Objective

Highlight flaky shatter texture and rich pistachio cream core.

## Why This Concept Works

Cross-section pastry cuts with emerald cream reveal perform strongly on dessert Reels.

## Visual Hook

A serrated blade slices cleanly through crisp golden pastry layers—revealing lush emerald pistachio cream inside.

## Required References

- `@PERSON_REFERENCE`: Pastry chef's hand (`@PERSON_REFERENCE`) holding a clean serrated patisserie knife.
- `@PRODUCT_REFERENCE`: Crisp golden laminated croissant (`@PRODUCT_REFERENCE`) crowned with crushed roasted pistachios and filled with velvety emerald pistachio crème.
- `@LOCATION_REFERENCE`: Minimalist pale limestone bakery counter (`@LOCATION_REFERENCE`) dusted with delicate pastry flakes.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pastry chef's hand (`@PERSON_REFERENCE`) holding a clean serrated patisserie knife)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist pale limestone bakery counter (`@LOCATION_REFERENCE`) dusted with delicate pastry flakes)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp golden laminated croissant (`@PRODUCT_REFERENCE`) crowned with crushed roasted pistachios and filled with velvety emerald pistachio crème)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as serrated knife edge meets the crisp golden crust of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the halves part gently, revealing airy butter layers and smooth emerald pistachio filling.

## Main Production Prompt

### A. Video Objective
Highlight flaky shatter texture and rich pistachio cream core.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Pastry chef's hand (`@PERSON_REFERENCE`) holding a clean serrated patisserie knife preparing/serving Crisp golden laminated croissant (`@PRODUCT_REFERENCE`) crowned with crushed roasted pistachios and filled with velvety emerald pistachio crème.

### D. Environment, Physical Geography & Prop Continuity
Minimalist pale limestone bakery counter (`@LOCATION_REFERENCE`) dusted with delicate pastry flakes. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 30-degree angle, 24fps.

### F. Lighting
Soft 4800K patisserie window light highlighting flaky golden edges and emerald cream.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as serrated knife edge meets the crisp golden crust of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the halves part gently, revealing airy butter layers and smooth emerald pistachio filling.

### H. Audio
Crisp delicate flaky pastry shatter and soft knife slice. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crushed soggy flat bread, neon artificial green slime, garbled bakery tags, or distorted fingers.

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
