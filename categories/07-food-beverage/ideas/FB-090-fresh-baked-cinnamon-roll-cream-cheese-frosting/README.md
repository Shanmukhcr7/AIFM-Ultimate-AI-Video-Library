# FB-090: The Warm Cinnamon Roll Cream Cheese Frosting Melt

Category: Food and Beverage Commercials
Subcategory: Artisan Bakery & Pastry
Concept ID: FB-090
Target Audience: Bakery buyers and comfort dessert fans aged 18–55
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a pale oak counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` spreads ivory cream cheese frosting across a steaming cinnamon roll (`@PRODUCT_REFERENCE`), watching it melt into warm cinnamon spirals.

## Creative Objective

Highlight pillowy brioche softness and glossy melting vanilla glaze.

## Why This Concept Works

Frosting melting into warm cinnamon spirals is pure bakery comfort.

## Visual Hook

Whipped vanilla cream cheese frosting glides over a steaming cinnamon roll—melting gently into every caramelized swirl.

## Required References

- `@PERSON_REFERENCE`: Baker's hand (`@PERSON_REFERENCE`) spreading frosting cleanly with an offset palette knife.
- `@PRODUCT_REFERENCE`: Warm pillowy swirled brioche cinnamon roll (`@PRODUCT_REFERENCE`) coated with melting ivory vanilla bean cream cheese glaze.
- `@LOCATION_REFERENCE`: Warm sunlit rustic ceramic baking dish on pale oak (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Baker's hand (`@PERSON_REFERENCE`) spreading frosting cleanly with an offset palette knife)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit rustic ceramic baking dish on pale oak (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm pillowy swirled brioche cinnamon roll (`@PRODUCT_REFERENCE`) coated with melting ivory vanilla bean cream cheese glaze)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of steaming golden swirled cinnamon roll (`@PRODUCT_REFERENCE`) fresh from oven.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps creamy ivory frosting smoothly across the top, melting softly into crevices.

## Main Production Prompt

### A. Video Objective
Highlight pillowy brioche softness and glossy melting vanilla glaze.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Baker's hand (`@PERSON_REFERENCE`) spreading frosting cleanly with an offset palette knife preparing/serving Warm pillowy swirled brioche cinnamon roll (`@PRODUCT_REFERENCE`) coated with melting ivory vanilla bean cream cheese glaze.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit rustic ceramic baking dish on pale oak (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 30-degree angle, 24fps.

### F. Lighting
Warm 4400K morning bakery window light glinting off melting vanilla frosting.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of steaming golden swirled cinnamon roll (`@PRODUCT_REFERENCE`) fresh from oven.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps creamy ivory frosting smoothly across the top, melting softly into crevices.

### H. Audio
Soft warm spatula glide and quiet morning bakery stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid watery transparent sugar glaze, burnt black dry crust, messy splatter, or distorted fingers.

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
