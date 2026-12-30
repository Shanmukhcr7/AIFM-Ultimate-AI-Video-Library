# FB-092: The Fire-Charred Elote Street Corn Cotija Dusting

Category: Food and Beverage Commercials
Subcategory: Street Food & Comfort Bites
Concept ID: FB-092
Target Audience: Street food enthusiasts aged 16–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm night-market counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` showers snowy cotija cheese and crimson chili powder onto a steaming crema-brushed elote cob (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase juicy charred kernels, creamy coat, and crisp red-and-white garnish.

## Why This Concept Works

Close-up dusting over fire-charred kernels creates instant street-food allure.

## Visual Hook

Snowy cotija crumbles and bright crimson chili rain down over a blistered, crema-coated fire-charred sweet corn cob.

## Required References

- `@PERSON_REFERENCE`: Vendor's hand (`@PERSON_REFERENCE`) sprinkling snowy crumbly cotija cheese and red chili powder.
- `@PRODUCT_REFERENCE`: Blistered golden-charred sweet corn cob (`@PRODUCT_REFERENCE`) brushed in lime crema and dusted in snowy cotija and crimson tajín.
- `@LOCATION_REFERENCE`: Warm dark slate night-market counter (`@LOCATION_REFERENCE`) in crisp grill light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Vendor's hand (`@PERSON_REFERENCE`) sprinkling snowy crumbly cotija cheese and red chili powder)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm dark slate night-market counter (`@LOCATION_REFERENCE`) in crisp grill light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Blistered golden-charred sweet corn cob (`@PRODUCT_REFERENCE`) brushed in lime crema and dusted in snowy cotija and crimson tajín)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of steaming blistered corn cob (`@PRODUCT_REFERENCE`) coated evenly in pale lime crema.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sprinkles snowy cotija and bright red chili evenly across the kernels.

## Main Production Prompt

### A. Video Objective
Showcase juicy charred kernels, creamy coat, and crisp red-and-white garnish.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Vendor's hand (`@PERSON_REFERENCE`) sprinkling snowy crumbly cotija cheese and red chili powder preparing/serving Blistered golden-charred sweet corn cob (`@PRODUCT_REFERENCE`) brushed in lime crema and dusted in snowy cotija and crimson tajín.

### D. Environment, Physical Geography & Prop Continuity
Warm dark slate night-market counter (`@LOCATION_REFERENCE`) in crisp grill light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked horizontally on cob, 24fps.

### F. Lighting
Warm 3800K street-stall light catching falling snowy cheese and bright chili flakes.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of steaming blistered corn cob (`@PRODUCT_REFERENCE`) coated evenly in pale lime crema.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sprinkles snowy cotija and bright red chili evenly across the kernels.

### H. Audio
Soft grill ember crackle and quiet evening market hum. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry shriveled kernels, burnt black charcoal mess, plastic forks, or distorted fingers.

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
