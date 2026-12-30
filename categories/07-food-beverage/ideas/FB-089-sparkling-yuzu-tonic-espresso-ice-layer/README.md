# FB-089: The Crisp Sparkling Yuzu Espresso Tonic Layer

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee & Tea
Concept ID: FB-089
Target Audience: Specialty coffee explorers and summer café buyers aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a pale concrete café bar (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours dark espresso slowly over sparkling yuzu tonic (`@PRODUCT_REFERENCE`), creating floating amber-citrus plumes.

## Creative Objective

Showcase crisp amber-on-gold contrast and lively tonic effervescence.

## Why This Concept Works

Espresso tonic pours are endlessly visually dynamic and refreshing.

## Visual Hook

Hot crema-rich espresso hits sparkling yuzu tonic over crystal ice—suspending golden-brown plumes inside citrus fizz.

## Required References

- `@PERSON_REFERENCE`: Barista's hand (`@PERSON_REFERENCE`) gently pouring espresso from a small glass shot cup.
- `@PRODUCT_REFERENCE`: Tall crystal glass (`@PRODUCT_REFERENCE`) of sparkling pale-gold yuzu tonic and crystal ice receiving a dark crema-rich espresso float.
- `@LOCATION_REFERENCE`: Sunlit minimalist pale concrete café bar (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Barista's hand (`@PERSON_REFERENCE`) gently pouring espresso from a small glass shot cup)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist pale concrete café bar (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tall crystal glass (`@PRODUCT_REFERENCE`) of sparkling pale-gold yuzu tonic and crystal ice receiving a dark crema-rich espresso float)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crystal clear sparkling yuzu tonic effervescing briskly around ice cubes in `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours dark espresso gently over the top ice cube, forming layered amber-gold plumes.

## Main Production Prompt

### A. Video Objective
Showcase crisp amber-on-gold contrast and lively tonic effervescence.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Barista's hand (`@PERSON_REFERENCE`) gently pouring espresso from a small glass shot cup preparing/serving Tall crystal glass (`@PRODUCT_REFERENCE`) of sparkling pale-gold yuzu tonic and crystal ice receiving a dark crema-rich espresso float.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist pale concrete café bar (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at glass height, 24fps.

### F. Lighting
Bright 5000K daylight refracting through sparkling tonic bubbles and amber crema.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crystal clear sparkling yuzu tonic effervescing briskly around ice cubes in `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours dark espresso gently over the top ice cube, forming layered amber-gold plumes.

### H. Audio
Brisk citrus tonic fizz and soft liquid pour. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid overflowing brown foam volcano, muddy opaque gray liquid, plastic cups, or distorted fingers.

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
