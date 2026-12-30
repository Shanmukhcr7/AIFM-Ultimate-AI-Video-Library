# FB-025: The Crisp Golden Ghee-Roast Masala Dosa Fold & Tear

Category: Food and Beverage Commercials
Subcategory: South Asian Gastronomy
Concept ID: FB-025
Target Audience: Global foodies and Indian breakfast lovers aged 18–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit South Indian café table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tears a crisp caramelized corner cleanly off a golden ghee-roast dosa (`@PRODUCT_REFERENCE`) on banana leaf and dips it into fresh white coconut chutney.

## Creative Objective

Celebrate unmistakable dosa crispness and vibrant banana-leaf breakfast craft.

## Why This Concept Works

Golden paper-thin dosa tear + crisp crunch + coconut chutney dip on banana leaf is iconic culinary joy.

## Visual Hook

Fingertips tear a paper-thin caramelized golden ghee-roast dosa—audible crisp crackle before dipping straight into creamy white coconut chutney.

## Required References

- `@PERSON_REFERENCE`: Diner's fingers (`@PERSON_REFERENCE`) with natural skin texture over a sunlit brass/steel plate.
- `@PRODUCT_REFERENCE`: Paper-thin caramelized golden-brown ghee-roast masala dosa (`@PRODUCT_REFERENCE`) served on fresh green banana leaf beside white coconut chutney and steaming sambar bowl.
- `@LOCATION_REFERENCE`: Sunlit heritage South Indian café teak table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diner's fingers (`@PERSON_REFERENCE`) with natural skin texture over a sunlit brass/steel plate)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit heritage South Indian café teak table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Paper-thin caramelized golden-brown ghee-roast masala dosa (`@PRODUCT_REFERENCE`) served on fresh green banana leaf beside white coconut chutney and steaming sambar bowl)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` tears a crisp golden-brown corner cleanly off `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` dips the crisp dosa edge smoothly into snowy-white coconut chutney tempered with mustard seeds.

## Main Production Prompt

### A. Video Objective
Celebrate unmistakable dosa crispness and vibrant banana-leaf breakfast craft.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Diner's fingers (`@PERSON_REFERENCE`) with natural skin texture over a sunlit brass/steel plate preparing/serving Paper-thin caramelized golden-brown ghee-roast masala dosa (`@PRODUCT_REFERENCE`) served on fresh green banana leaf beside white coconut chutney and steaming sambar bowl.

### D. Environment, Physical Geography & Prop Continuity
Sunlit heritage South Indian café teak table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at banana-leaf plate height, 24fps.

### F. Lighting
Warm crisp morning sunlight (4700K) catching caramelized golden dosa sheen and fresh green banana leaf.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` tears a crisp golden-brown corner cleanly off `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` dips the crisp dosa edge smoothly into snowy-white coconut chutney tempered with mustard seeds.

### H. Audio
Crisp unmistakable paper-thin roasted dosa crackle-crunch and peaceful morning café ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid limp pale soggy pancake, messy spilled chutney, plastic foam plate, or distorted fingers.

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
