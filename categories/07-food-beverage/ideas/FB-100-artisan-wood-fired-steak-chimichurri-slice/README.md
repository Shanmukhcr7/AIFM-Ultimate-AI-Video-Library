# FB-100: The Wood-Fired Ribeye Rested Slice & Bright Chimichurri Spoon

Category: Food and Beverage Commercials
Subcategory: BBQ & Slow-Smoked Grill
Concept ID: FB-100
Target Audience: Steakhouse diners and grill enthusiasts aged 22–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a walnut butcher block (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slices a rested wood-fired ribeye (`@PRODUCT_REFERENCE`) cleanly into ruby medallions and spoons bright emerald chimichurri across.

## Creative Objective

Showcase crisp Maillard crust, juicy ruby center, and vibrant green herb contrast.

## Why This Concept Works

Charred crust + ruby center + bright green chimichurri is peak carnivorous visual storytelling.

## Visual Hook

A chef's blade reveals a rosy medium-rare ribeye center—crowned immediately with bright emerald parsley-garlic chimichurri.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) slicing then spooning vibrant herb chimichurri.
- `@PRODUCT_REFERENCE`: Crisp mahogany-crusted wood-fired ribeye steak (`@PRODUCT_REFERENCE`) sliced cleanly to medium-rare ruby center and crowned with emerald parsley chimichurri.
- `@LOCATION_REFERENCE`: Warm walnut butcher-block board (`@LOCATION_REFERENCE`) in bistro evening light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) slicing then spooning vibrant herb chimichurri)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut butcher-block board (`@LOCATION_REFERENCE`) in bistro evening light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp mahogany-crusted wood-fired ribeye steak (`@PRODUCT_REFERENCE`) sliced cleanly to medium-rare ruby center and crowned with emerald parsley chimichurri)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as sharp blade slices cleanly through crisp crust into ruby medium-rare `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` spoons bright emerald parsley chimichurri smoothly across the fanned slices.

## Main Production Prompt

### A. Video Objective
Showcase crisp Maillard crust, juicy ruby center, and vibrant green herb contrast.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) slicing then spooning vibrant herb chimichurri preparing/serving Crisp mahogany-crusted wood-fired ribeye steak (`@PRODUCT_REFERENCE`) sliced cleanly to medium-rare ruby center and crowned with emerald parsley chimichurri.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut butcher-block board (`@LOCATION_REFERENCE`) in bistro evening light. Fixed spatial positions throughout.

### E. Cinematography
85mm prime at board eye-level, 24fps.

### F. Lighting
Warm 3700K bistro spot light gleaming across sliced ruby beef and herb oil.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as sharp blade slices cleanly through crisp crust into ruby medium-rare `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` spoons bright emerald parsley chimichurri smoothly across the fanned slices.

### H. Audio
Crisp sear-crust knife slice and quiet evening bistro ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid gray overcooked dry leather, bloody raw puddle, dull gray herbs, or distorted fingers.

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
