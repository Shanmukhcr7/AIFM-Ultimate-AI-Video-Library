# FB-020: The Crushed Strawberry & Iced Matcha Three-Layer Latte

Category: Food and Beverage Commercials
Subcategory: Trendy Café Beverages
Concept ID: FB-020
Target Audience: Gen-Z café culture & beverage creators aged 16–35
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit café wooden counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours vibrant jade ceremonial matcha smoothly over iced oat milk and ruby crushed strawberry purée (`@PRODUCT_REFERENCE`), creating a crisp three-layer gradient.

## Creative Objective

Showcase vibrant natural fruit-and-tea tri-color visual contrast.

## Why This Concept Works

Strawberry-matcha three-layer pours are one of the most viral specialty café aesthetics globally.

## Visual Hook

Ruby crushed strawberries, snowy oat milk, and vibrant jade matcha—three distinct sunlit layers forming in one clear glass.

## Required References

- `@PERSON_REFERENCE`: Barista's hand (`@PERSON_REFERENCE`) wearing a clean cream cotton cuff.
- `@PRODUCT_REFERENCE`: Clear glass tumbler (`@PRODUCT_REFERENCE`) layered with ruby crushed fresh strawberry purée at the base, creamy oat milk over crystal ice, and vibrant jade matcha poured smoothly on top.
- `@LOCATION_REFERENCE`: Sunlit minimalist café wooden counter (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Barista's hand (`@PERSON_REFERENCE`) wearing a clean cream cotton cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist café wooden counter (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clear glass tumbler (`@PRODUCT_REFERENCE`) layered with ruby crushed fresh strawberry purée at the base, creamy oat milk over crystal ice, and vibrant jade matcha poured smoothly on top)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up showing the ruby strawberry base and crystal-iced ivory oat milk inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours vibrant jade matcha gently over top ice cubes, completing the clean three-layer drink.

## Main Production Prompt

### A. Video Objective
Showcase vibrant natural fruit-and-tea tri-color visual contrast.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Barista's hand (`@PERSON_REFERENCE`) wearing a clean cream cotton cuff preparing/serving Clear glass tumbler (`@PRODUCT_REFERENCE`) layered with ruby crushed fresh strawberry purée at the base, creamy oat milk over crystal ice, and vibrant jade matcha poured smoothly on top.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist café wooden counter (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at glass center height, 24fps.

### F. Lighting
Bright crisp morning sunlight (5000K) illuminating ruby strawberry, ivory milk, and jade matcha.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up showing the ruby strawberry base and crystal-iced ivory oat milk inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours vibrant jade matcha gently over top ice cubes, completing the clean three-layer drink.

### H. Audio
Crisp ice clink, gentle liquid pour stream, and cheerful quiet morning café ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid muddy grey-brown mixed sludge, plastic disposable cup, garbled menu signs, or distorted fingers.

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
- **Duration:** 10 seconds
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
