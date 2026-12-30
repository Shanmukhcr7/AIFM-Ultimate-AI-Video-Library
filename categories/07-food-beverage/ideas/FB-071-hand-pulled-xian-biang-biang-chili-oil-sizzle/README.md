# FB-071: The Boiling Chili Oil Sizzle Over Hand-Pulled Ribbon Noodles

Category: Food and Beverage Commercials
Subcategory: Noodles & Comfort Bowls
Concept ID: FB-071
Target Audience: Spicy food fans and street-food explorers aged 18–45
Recommended Platform: TikTok / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Over a porcelain bowl of wide hand-pulled noodles (`@PRODUCT_REFERENCE`), `@PERSON_REFERENCE` ladles smoking hot oil onto crushed chilies and garlic, blooming crimson spice oil instantly.

## Creative Objective

Capture explosive chili-bloom sizzle and vivid scarlet oil color.

## Why This Concept Works

Hot oil blooming chilies on noodles delivers maximum visual and audio impact.

## Visual Hook

Smoking hot oil hits a mound of crimson chili flakes and minced garlic—erupting in a dramatic aromatic sizzle.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) pouring hot oil from a small steel ladle.
- `@PRODUCT_REFERENCE`: Wide hand-pulled wheat ribbon noodles (`@PRODUCT_REFERENCE`) topped with crushed crimson chili flakes, minced garlic, and scallions in a white porcelain bowl.
- `@LOCATION_REFERENCE`: Warm stainless and bamboo noodle kitchen counter (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) pouring hot oil from a small steel ladle)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm stainless and bamboo noodle kitchen counter (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wide hand-pulled wheat ribbon noodles (`@PRODUCT_REFERENCE`) topped with crushed crimson chili flakes, minced garlic, and scallions in a white porcelain bowl)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of dry crimson chili flakes, minced garlic, and scallions perched atop wide white noodles.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours hot shimmering oil directly over the spices, blooming bubbling scarlet oil and steam.

## Main Production Prompt

### A. Video Objective
Capture explosive chili-bloom sizzle and vivid scarlet oil color.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) pouring hot oil from a small steel ladle preparing/serving Wide hand-pulled wheat ribbon noodles (`@PRODUCT_REFERENCE`) topped with crushed crimson chili flakes, minced garlic, and scallions in a white porcelain bowl.

### D. Environment, Physical Geography & Prop Continuity
Warm stainless and bamboo noodle kitchen counter (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bowl rim height, 24fps.

### F. Lighting
Crisp 4200K kitchen overhead light catching rising aromatic steam and scarlet oil bubbles.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of dry crimson chili flakes, minced garlic, and scallions perched atop wide white noodles.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours hot shimmering oil directly over the spices, blooming bubbling scarlet oil and steam.

### H. Audio
Crisp explosive hot-oil chili sizzle hiss. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt black ash smoke, gray mushy pasta, plastic bowls, or distorted fingers.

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
