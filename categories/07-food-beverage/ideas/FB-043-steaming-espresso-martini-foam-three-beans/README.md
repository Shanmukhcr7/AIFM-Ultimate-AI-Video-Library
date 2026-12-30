# FB-043: The Velvety Espresso Martini Crema & Three Beans

Category: Food and Beverage Commercials
Subcategory: Craft Cocktails & Hospitality
Concept ID: FB-043
Target Audience: Cocktail bar patrons and hospitality buyers aged 21–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a moody brass-and-marble cocktail bar (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours a freshly shaken espresso cocktail cleanly into a chilled coupe (`@PRODUCT_REFERENCE`) and sets three whole roasted beans delicately atop the velvety foam.

## Creative Objective

Show thick micro-foam head retention and refined cocktail-bar polish.

## Why This Concept Works

Watching velvet espresso crema rise and receive three neat coffee beans is iconic bar craft.

## Visual Hook

Thick ivory-tan crema foam settles calmly in a chilled coupe as brass tweezers place three roasted coffee beans neatly at center.

## Required References

- `@PERSON_REFERENCE`: Bartender's hand (`@PERSON_REFERENCE`) wearing a crisp black waistcoat cuff holding brass tweezers.
- `@PRODUCT_REFERENCE`: Chilled crystal coupe glass (`@PRODUCT_REFERENCE`) holding dark velvet espresso cocktail crowned with thick ivory-tan crema foam and three whole roasted coffee beans.
- `@LOCATION_REFERENCE`: Moody warm-lit brass-and-marble evening cocktail bar (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Bartender's hand (`@PERSON_REFERENCE`) wearing a crisp black waistcoat cuff holding brass tweezers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody warm-lit brass-and-marble evening cocktail bar (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Chilled crystal coupe glass (`@PRODUCT_REFERENCE`) holding dark velvet espresso cocktail crowned with thick ivory-tan crema foam and three whole roasted coffee beans)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as rich velvety espresso cocktail streams smoothly from a Hawthorne strainer into `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` places three whole roasted coffee beans cleanly onto the thick tan foam cap.

## Main Production Prompt

### A. Video Objective
Show thick micro-foam head retention and refined cocktail-bar polish.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Bartender's hand (`@PERSON_REFERENCE`) wearing a crisp black waistcoat cuff holding brass tweezers preparing/serving Chilled crystal coupe glass (`@PRODUCT_REFERENCE`) holding dark velvet espresso cocktail crowned with thick ivory-tan crema foam and three whole roasted coffee beans.

### D. Environment, Physical Geography & Prop Continuity
Moody warm-lit brass-and-marble evening cocktail bar (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at coupe rim height, 24fps.

### F. Lighting
Warm 3200K bar back-lighting illuminating thick velvety tan foam and crystal coupe stem.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as rich velvety espresso cocktail streams smoothly from a Hawthorne strainer into `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` places three whole roasted coffee beans cleanly onto the thick tan foam cap.

### H. Audio
Crisp chilled shaker pour, delicate bean settle, and quiet moody evening bar stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid runny dark black water with zero foam, overflowing spills, garbled bar bottle labels, or distorted fingers.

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
