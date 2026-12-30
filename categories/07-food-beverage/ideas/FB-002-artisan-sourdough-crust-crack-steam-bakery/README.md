# FB-002: The Blistered Artisan Sourdough Tear & Morning Steam

Category: Food and Beverage Commercials
Subcategory: Artisan Bakery & Bread
Concept ID: FB-002
Target Audience: Home bakers, foodies, and bakery brand buyers aged 20–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit flour-dusted oak counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tears a warm blistered sourdough boule (`@PRODUCT_REFERENCE`) gently in half, releasing fragrant curling steam from its airy open crumb.

## Creative Objective

Make crust crunch and warm crumb freshness visceral through screen.

## Why This Concept Works

Sourdough crust crackle + backlit rising crumb steam is one of the highest-retention food ASMR hooks.

## Visual Hook

Fingertips tear open a crisp blistered sourdough loaf—releasing curling warm morning steam from airy honeycomb crumb.

## Required References

- `@PERSON_REFERENCE`: Baker's hands (`@PERSON_REFERENCE`) wearing a clean flour-dusted natural linen apron cuff.
- `@PRODUCT_REFERENCE`: Blistered golden-mahogany country sourdough boule (`@PRODUCT_REFERENCE`) with crisp ear score and airy honeycomb crumb.
- `@LOCATION_REFERENCE`: Sunlit oak bakery counter (`@LOCATION_REFERENCE`) dusted lightly with fine stone-ground flour.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Baker's hands (`@PERSON_REFERENCE`) wearing a clean flour-dusted natural linen apron cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit oak bakery counter (`@LOCATION_REFERENCE`) dusted lightly with fine stone-ground flour)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Blistered golden-mahogany country sourdough boule (`@PRODUCT_REFERENCE`) with crisp ear score and airy honeycomb crumb)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` grips `@PRODUCT_REFERENCE` firmly and cracks the blistered golden crust cleanly.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, both halves pull apart revealing airy honeycomb crumb and soft sunlit steam rising.

## Main Production Prompt

### A. Video Objective
Make crust crunch and warm crumb freshness visceral through screen.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Baker's hands (`@PERSON_REFERENCE`) wearing a clean flour-dusted natural linen apron cuff preparing/serving Blistered golden-mahogany country sourdough boule (`@PRODUCT_REFERENCE`) with crisp ear score and airy honeycomb crumb.

### D. Environment, Physical Geography & Prop Continuity
Sunlit oak bakery counter (`@LOCATION_REFERENCE`) dusted lightly with fine stone-ground flour. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at counter height, 24fps.

### F. Lighting
Warm 4400K morning bakery window backlight illuminating curling steam wisps.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` grips `@PRODUCT_REFERENCE` firmly and cracks the blistered golden crust cleanly.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, both halves pull apart revealing airy honeycomb crumb and soft sunlit steam rising.

### H. Audio
Crisp unmistakable blistered sourdough crust crackle-crunch and quiet morning bakery stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soggy gummy raw dough, garbled bakery paper bags, extra hands, or distorted fingers.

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
