# FB-009: The Slow-Simmered Tonkotsu Ramen Steam & Noodle Lift

Category: Food and Beverage Commercials
Subcategory: Savory Gastronomy & Noodles
Concept ID: FB-009
Target Audience: Foodies and restaurant diners aged 18–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm cedar ramen counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides bamboo chopsticks smoothly into a steaming dark ceramic bowl of tonkotsu ramen (`@PRODUCT_REFERENCE`) and lifts glistening broth-coated noodles cleanly upward.

## Creative Objective

Make savory umami richness, jammy egg yolk, and rising broth steam irresistible.

## Why This Concept Works

Chopstick noodle-lift shots in warm backlit steam are timeless culinary engagement magnets.

## Visual Hook

Bamboo chopsticks dip into rich steaming tonkotsu broth and lift glistening springy noodles cleanly through warm evening steam.

## Required References

- `@PERSON_REFERENCE`: Diner's hand (`@PERSON_REFERENCE`) holding natural bamboo chopsticks.
- `@PRODUCT_REFERENCE`: Handmade dark ceramic ramen bowl (`@PRODUCT_REFERENCE`) brimming with rich creamy tonkotsu broth, braised chashu pork belly, jammy soft-boiled ajitama egg, and springy wheat noodles.
- `@LOCATION_REFERENCE`: Warm evening cedar ramen counter (`@LOCATION_REFERENCE`) with soft lantern glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diner's hand (`@PERSON_REFERENCE`) holding natural bamboo chopsticks)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening cedar ramen counter (`@LOCATION_REFERENCE`) with soft lantern glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Handmade dark ceramic ramen bowl (`@PRODUCT_REFERENCE`) brimming with rich creamy tonkotsu broth, braised chashu pork belly, jammy soft-boiled ajitama egg, and springy wheat noodles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up framing the rich tonkotsu bowl (`@PRODUCT_REFERENCE`), chashu slice, and jammy ajitama egg glistening in warm steam.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts glistening springy wheat noodles smoothly upward with bamboo chopsticks as steam curls.

## Main Production Prompt

### A. Video Objective
Make savory umami richness, jammy egg yolk, and rising broth steam irresistible.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Diner's hand (`@PERSON_REFERENCE`) holding natural bamboo chopsticks preparing/serving Handmade dark ceramic ramen bowl (`@PRODUCT_REFERENCE`) brimming with rich creamy tonkotsu broth, braised chashu pork belly, jammy soft-boiled ajitama egg, and springy wheat noodles.

### D. Environment, Physical Geography & Prop Continuity
Warm evening cedar ramen counter (`@LOCATION_REFERENCE`) with soft lantern glow. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bowl rim height, 24fps.

### F. Lighting
Warm 3300K counter pendant light backlighting curling white broth steam and glossy noodles.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up framing the rich tonkotsu bowl (`@PRODUCT_REFERENCE`), chashu slice, and jammy ajitama egg glistening in warm steam.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts glistening springy wheat noodles smoothly upward with bamboo chopsticks as steam curls.

### H. Audio
Subtle gentle warm broth slurp-drip and cozy quiet evening ramen counter ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid instant cup-noodle foam, messy splashed broth stains, extra chopsticks, or distorted fingers.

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
