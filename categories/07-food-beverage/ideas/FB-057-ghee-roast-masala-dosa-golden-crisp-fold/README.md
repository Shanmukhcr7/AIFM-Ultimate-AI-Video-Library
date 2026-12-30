# FB-057: The Paper-Crisp Golden Ghee Roast Dosa Fold

Category: Food and Beverage Commercials
Subcategory: Regional & Heritage Cuisine
Concept ID: FB-057
Target Audience: Foodies and South Indian dining audiences aged 18–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a seasoned cast-iron tawa (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` drizzles golden ghee and crisply folds a lacy amber ghee roast dosa (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase lacy golden Maillard crispness and fragrant ghee sizzle.

## Why This Concept Works

Lacy golden dosa edges curling off cast iron trigger instant sensory nostalgia.

## Visual Hook

Clarified golden ghee sizzles along lacy caramelized edges—as a steel turner folds a crisp dosa cone cleanly.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) holding a flat steel dosa turner.
- `@PRODUCT_REFERENCE`: Lacy, paper-thin golden-amber ghee roast dosa (`@PRODUCT_REFERENCE`) crisping on a seasoned cast-iron tawa.
- `@LOCATION_REFERENCE`: Clean seasoned cast-iron griddle station (`@LOCATION_REFERENCE`) in warm sunlit kitchen glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) holding a flat steel dosa turner)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean seasoned cast-iron griddle station (`@LOCATION_REFERENCE`) in warm sunlit kitchen glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Lacy, paper-thin golden-amber ghee roast dosa (`@PRODUCT_REFERENCE`) crisping on a seasoned cast-iron tawa)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 50mm close-up of lacy golden dosa edges crisping gently with tiny ghee bubbles on `@LOCATION_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides the steel turner smoothly underneath and folds `@PRODUCT_REFERENCE` into a crisp golden triangle.

## Main Production Prompt

### A. Video Objective
Showcase lacy golden Maillard crispness and fragrant ghee sizzle.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) holding a flat steel dosa turner preparing/serving Lacy, paper-thin golden-amber ghee roast dosa (`@PRODUCT_REFERENCE`) crisping on a seasoned cast-iron tawa.

### D. Environment, Physical Geography & Prop Continuity
Clean seasoned cast-iron griddle station (`@LOCATION_REFERENCE`) in warm sunlit kitchen glow. Fixed spatial positions throughout.

### E. Cinematography
50mm prime at low 25-degree griddle angle, 24fps.

### F. Lighting
Warm 4000K kitchen side light glinting off golden melted ghee and caramelized lace.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 50mm close-up of lacy golden dosa edges crisping gently with tiny ghee bubbles on `@LOCATION_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides the steel turner smoothly underneath and folds `@PRODUCT_REFERENCE` into a crisp golden triangle.

### H. Audio
Delicate buttery ghee sizzle and crisp lacy edge crackle. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt black charcoal crust, torn soggy batter, rusty dirty griddle, or distorted fingers.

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
