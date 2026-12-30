# FB-032: The Fresh Ginger, Lemon & Honey Glass Infusion

Category: Food and Beverage Commercials
Subcategory: Wellness Teas & Comfort Drinks
Concept ID: FB-032
Target Audience: Wellness & cozy home-drink audiences aged 22–60
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a cozy wooden table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours steaming clear hot water from a glass kettle over sliced fresh ginger, bright lemon, and golden raw honey inside a clear mug (`@PRODUCT_REFERENCE`).

## Creative Objective

Show pure whole-ingredient wellness comfort in luminous glass.

## Why This Concept Works

Fresh ginger + lemon + honey infusion pours spike every autumn and winter morning.

## Visual Hook

Steaming clear water pours over fresh sliced ginger, bright lemon, and golden raw honey—swirling amber warmth in clear glass.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean oatmeal knit sweater cuff holding a glass teapot.
- `@PRODUCT_REFERENCE`: Clear double-walled glass mug (`@PRODUCT_REFERENCE`) holding sliced fresh golden ginger coins, bright yellow lemon wheel, and raw honey receiving steaming hot water.
- `@LOCATION_REFERENCE`: Sunlit wooden kitchen table (`@LOCATION_REFERENCE`) in crisp rainy-morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean oatmeal knit sweater cuff holding a glass teapot)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit wooden kitchen table (`@LOCATION_REFERENCE`) in crisp rainy-morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clear double-walled glass mug (`@PRODUCT_REFERENCE`) holding sliced fresh golden ginger coins, bright yellow lemon wheel, and raw honey receiving steaming hot water)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of fresh ginger coins, bright lemon wheel, and golden honey pooled inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, steaming clear water pours smoothly into the glass, swirling the golden honey into luminous amber infusion.

## Main Production Prompt

### A. Video Objective
Show pure whole-ingredient wellness comfort in luminous glass.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean oatmeal knit sweater cuff holding a glass teapot preparing/serving Clear double-walled glass mug (`@PRODUCT_REFERENCE`) holding sliced fresh golden ginger coins, bright yellow lemon wheel, and raw honey receiving steaming hot water.

### D. Environment, Physical Geography & Prop Continuity
Sunlit wooden kitchen table (`@LOCATION_REFERENCE`) in crisp rainy-morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at mug height, 24fps.

### F. Lighting
Soft morning window light (4800K) illuminating rising steam, bright yellow lemon, and swirling golden honey.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of fresh ginger coins, bright lemon wheel, and golden honey pooled inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, steaming clear water pours smoothly into the glass, swirling the golden honey into luminous amber infusion.

### H. Audio
Soothing hot water pour stream, subtle soft glass clink, and peaceful rainy morning stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid murky brown swamp water, garbled tea bag paper tags, overflowing spills, or distorted fingers.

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
