# FB-008: The Laminated Butter Croissant Honeycomb Split

Category: Food and Beverage Commercials
Subcategory: Artisan Viennoiserie & Bakery
Concept ID: FB-008
Target Audience: Bakery lovers and café patrons aged 18–55
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit Parisian marble table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls a golden flaky butter croissant (`@PRODUCT_REFERENCE`) gently apart, scattering crisp caramelized flakes cleanly onto oak and revealing open spiral layers.

## Creative Objective

Showcase textbook 27-layer lamination, crisp shattering crust, and tender buttered crumb.

## Why This Concept Works

Croissant-shatter ASMR + spiral honeycomb cross-sections dominate bakery social feeds.

## Visual Hook

Fingertips press a golden laminated croissant—releasing delicate paper-thin butter flakes and airy spiral honeycomb crumb.

## Required References

- `@PERSON_REFERENCE`: Baker's fingers (`@PERSON_REFERENCE`) with natural skin texture over a warm oak table.
- `@PRODUCT_REFERENCE`: Flaky golden-amber 27-layer French cultured-butter croissant (`@PRODUCT_REFERENCE`) shattering delicately as fingers split it open to reveal airy spiral honeycomb crumb.
- `@LOCATION_REFERENCE`: Sunlit Parisian marble café table (`@LOCATION_REFERENCE`) beside a porcelain espresso cup.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Baker's fingers (`@PERSON_REFERENCE`) with natural skin texture over a warm oak table)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Parisian marble café table (`@LOCATION_REFERENCE`) beside a porcelain espresso cup)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Flaky golden-amber 27-layer French cultured-butter croissant (`@PRODUCT_REFERENCE`) shattering delicately as fingers split it open to reveal airy spiral honeycomb crumb)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` squeezes `@PRODUCT_REFERENCE` lightly, shattering delicate golden-brown surface flakes.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, both halves pull smoothly apart revealing airy tender spiral honeycomb layers.

## Main Production Prompt

### A. Video Objective
Showcase textbook 27-layer lamination, crisp shattering crust, and tender buttered crumb.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Baker's fingers (`@PERSON_REFERENCE`) with natural skin texture over a warm oak table preparing/serving Flaky golden-amber 27-layer French cultured-butter croissant (`@PRODUCT_REFERENCE`) shattering delicately as fingers split it open to reveal airy spiral honeycomb crumb.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Parisian marble café table (`@LOCATION_REFERENCE`) beside a porcelain espresso cup. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked tightly on the croissant center, 24fps.

### F. Lighting
Warm crisp morning window sunbeams (4700K) catching translucent caramelized butter flakes.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` squeezes `@PRODUCT_REFERENCE` lightly, shattering delicate golden-brown surface flakes.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, both halves pull smoothly apart revealing airy tender spiral honeycomb layers.

### H. Audio
Crisp unmistakable paper-thin flaky crust shatter-crunch and quiet morning café stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat dense bread roll, burnt black crust, messy soggy jam smear, or distorted fingers.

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
