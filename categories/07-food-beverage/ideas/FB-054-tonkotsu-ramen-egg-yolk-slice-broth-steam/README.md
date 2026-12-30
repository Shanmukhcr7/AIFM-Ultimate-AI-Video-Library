# FB-054: The Ajitama Ramen Egg Split Over Steaming Tonkotsu Broth

Category: Food and Beverage Commercials
Subcategory: Noodles & Comfort Bowls
Concept ID: FB-054
Target Audience: Foodies and Japanese dining fans aged 18–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm cedar ramen bar (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` gently parts a marinated ajitama egg atop steaming tonkotsu ramen (`@PRODUCT_REFERENCE`), revealing molten amber yolk.

## Creative Objective

Capture jammy yolk sheen, rising broth steam, and savory umami warmth.

## Why This Concept Works

The jammy egg split over steaming ramen is a timeless culinary close-up hook.

## Visual Hook

Bamboo chopsticks gently split a marinated ramen egg—releasing glossy sunset-amber jammy yolk into steaming broth.

## Required References

- `@PERSON_REFERENCE`: Diner's hands (`@PERSON_REFERENCE`) holding natural bamboo chopsticks.
- `@PRODUCT_REFERENCE`: Dark stoneware bowl of rich ivory tonkotsu ramen (`@PRODUCT_REFERENCE`) with charred chashu, scallions, nori, and jammy marinated ajitama egg.
- `@LOCATION_REFERENCE`: Warm cedar ramen bar counter (`@LOCATION_REFERENCE`) in soft evening izakaya light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diner's hands (`@PERSON_REFERENCE`) holding natural bamboo chopsticks)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm cedar ramen bar counter (`@LOCATION_REFERENCE`) in soft evening izakaya light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Dark stoneware bowl of rich ivory tonkotsu ramen (`@PRODUCT_REFERENCE`) with charred chashu, scallions, nori, and jammy marinated ajitama egg)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of steaming tonkotsu ramen bowl (`@PRODUCT_REFERENCE`) with crisp scallions and whole marinated egg.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` parts the egg softly with bamboo chopsticks, exposing glossy jammy amber yolk.

## Main Production Prompt

### A. Video Objective
Capture jammy yolk sheen, rising broth steam, and savory umami warmth.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Diner's hands (`@PERSON_REFERENCE`) holding natural bamboo chopsticks preparing/serving Dark stoneware bowl of rich ivory tonkotsu ramen (`@PRODUCT_REFERENCE`) with charred chashu, scallions, nori, and jammy marinated ajitama egg.

### D. Environment, Physical Geography & Prop Continuity
Warm cedar ramen bar counter (`@LOCATION_REFERENCE`) in soft evening izakaya light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked above bowl rim, 24fps.

### F. Lighting
Warm 3600K pendant key light glinting off golden broth droplets and amber yolk.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of steaming tonkotsu ramen bowl (`@PRODUCT_REFERENCE`) with crisp scallions and whole marinated egg.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` parts the egg softly with bamboo chopsticks, exposing glossy jammy amber yolk.

### H. Audio
Gentle broth simmer whisper and quiet izakaya evening room tone. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dry chalky hard-boiled yolk, plastic chopsticks, garbled Japanese signage, or distorted fingers.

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
