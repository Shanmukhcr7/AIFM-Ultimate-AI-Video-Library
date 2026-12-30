# FB-059: The Lacy-Edge Smash Burger Sear & Cheddar Melt

Category: Food and Beverage Commercials
Subcategory: Burgers & Comfort Grill
Concept ID: FB-059
Target Audience: Burger lovers and QSR diners aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sizzling stainless flat-top (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` scrapes a crispy lacy-edge smash patty (`@PRODUCT_REFERENCE`) clean off the steel and stacks it with melting cheddar.

## Creative Objective

Capture Maillard crust texture, audible sizzle, and rich cheddar gloss.

## Why This Concept Works

Lacy-edge smash crusts are the visual signature of modern craft burger culture.

## Visual Hook

Lacy caramelized beef edges sizzle violently on steel—while sharp cheddar melts into a glossy golden blanket.

## Required References

- `@PERSON_REFERENCE`: Grill cook's hand (`@PERSON_REFERENCE`) holding a heavy stainless burger spatula.
- `@PRODUCT_REFERENCE`: Double crispy lacy-edge smash burger (`@PRODUCT_REFERENCE`) blanketed in glistening melted sharp cheddar on a toasted brioche bun.
- `@LOCATION_REFERENCE`: Gleaming stainless steel flat-top grill (`@LOCATION_REFERENCE`) in crisp diner light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Grill cook's hand (`@PERSON_REFERENCE`) holding a heavy stainless burger spatula)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Gleaming stainless steel flat-top grill (`@LOCATION_REFERENCE`) in crisp diner light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Double crispy lacy-edge smash burger (`@PRODUCT_REFERENCE`) blanketed in glistening melted sharp cheddar on a toasted brioche bun)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 50mm close-up of lacy-edged beef patties sizzling fiercely as cheddar squares begin softening.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` scrapes the crisp caramelized crust cleanly and stacks both patties onto toasted brioche.

## Main Production Prompt

### A. Video Objective
Capture Maillard crust texture, audible sizzle, and rich cheddar gloss.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Grill cook's hand (`@PERSON_REFERENCE`) holding a heavy stainless burger spatula preparing/serving Double crispy lacy-edge smash burger (`@PRODUCT_REFERENCE`) blanketed in glistening melted sharp cheddar on a toasted brioche bun.

### D. Environment, Physical Geography & Prop Continuity
Gleaming stainless steel flat-top grill (`@LOCATION_REFERENCE`) in crisp diner light. Fixed spatial positions throughout.

### E. Cinematography
50mm prime at griddle height, 24fps.

### F. Lighting
Warm 3800K overhead hood light catching rendered beef gloss and melted cheddar.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 50mm close-up of lacy-edged beef patties sizzling fiercely as cheddar squares begin softening.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` scrapes the crisp caramelized crust cleanly and stacks both patties onto toasted brioche.

### H. Audio
Crisp high-heat flat-top sizzle and metallic spatula scrape. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry gray hockey-puck patties, burnt black ash, greasy dirty wall tiles, or distorted fingers.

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
