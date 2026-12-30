# FB-004: The Wood-Fired Margherita Blistered Crust & Cheese Pull

Category: Food and Beverage Commercials
Subcategory: Artisan Pizzeria & Dining
Concept ID: FB-004
Target Audience: Foodies and restaurant diners aged 18–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm evening trattoria table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts one steaming slice of blistered Neapolitan Margherita (`@PRODUCT_REFERENCE`), stretching warm melted fior di latte cleanly in soft golden light.

## Creative Objective

Highlight charred cornicione blisters, fresh basil vibrancy, and melty cheese stretch.

## Why This Concept Works

Leopard-spotted wood-fired crust + clean cheese stretch triggers immediate dinner cravings.

## Visual Hook

Fingertips lift a steaming leopard-spotted Neapolitan slice—stretching a clean glossy ribbon of melted fior di latte mozzarella.

## Required References

- `@PERSON_REFERENCE`: Diner's hands (`@PERSON_REFERENCE`) with natural skin texture in warm evening restaurant light.
- `@PRODUCT_REFERENCE`: Leopard-spotted blistered Neapolitan Margherita pizza (`@PRODUCT_REFERENCE`) with vibrant San Marzano tomato sauce, melted fior di latte mozzarella, and fresh basil leaves.
- `@LOCATION_REFERENCE`: Warm rustic olive-wood pizzeria table (`@LOCATION_REFERENCE`) lit by soft evening trattoria glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diner's hands (`@PERSON_REFERENCE`) with natural skin texture in warm evening restaurant light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm rustic olive-wood pizzeria table (`@LOCATION_REFERENCE`) lit by soft evening trattoria glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Leopard-spotted blistered Neapolitan Margherita pizza (`@PRODUCT_REFERENCE`) with vibrant San Marzano tomato sauce, melted fior di latte mozzarella, and fresh basil leaves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of steaming leopard-spotted Neapolitan pizza (`@PRODUCT_REFERENCE`) resting on ceramic.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts one slice smoothly upward, stretching a clean glossy mozzarella strand.

## Main Production Prompt

### A. Video Objective
Highlight charred cornicione blisters, fresh basil vibrancy, and melty cheese stretch.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Diner's hands (`@PERSON_REFERENCE`) with natural skin texture in warm evening restaurant light preparing/serving Leopard-spotted blistered Neapolitan Margherita pizza (`@PRODUCT_REFERENCE`) with vibrant San Marzano tomato sauce, melted fior di latte mozzarella, and fresh basil leaves.

### D. Environment, Physical Geography & Prop Continuity
Warm rustic olive-wood pizzeria table (`@LOCATION_REFERENCE`) lit by soft evening trattoria glow. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at table eye-level, 24fps.

### F. Lighting
Warm 3400K trattoria pendant light grazing glossy melted cheese and fresh basil.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of steaming leopard-spotted Neapolitan pizza (`@PRODUCT_REFERENCE`) resting on ceramic.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts one slice smoothly upward, stretching a clean glossy mozzarella strand.

### H. Audio
Soft delicate crisp crust lift and quiet cozy trattoria evening ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid greasy cardboard delivery box, burnt black charcoal mess, garbled menu cards, or distorted fingers.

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
