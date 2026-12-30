# FB-084: The Whole Cumin & Mustard Seed Tadka Ghee Bloom

Category: Food and Beverage Commercials
Subcategory: Spices & Culinary Aromatics
Concept ID: FB-084
Target Audience: Home cooks and Indian culinary brands aged 22–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Above a warm brass bowl of yellow dal (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours sizzling spiced ghee tadka (`@PRODUCT_REFERENCE`) with crackling cumin, chilies, and curry leaves.

## Creative Objective

Capture the crackling auditory and visual magic of traditional Indian tempering.

## Why This Concept Works

Tadka sizzle pouring over golden dal is unmistakable culinary theater.

## Visual Hook

Crackling mustard seeds, whole red chilies, and crisp curry leaves bloom in golden ghee—pouring violently fragrant over warm dal.

## Required References

- `@PERSON_REFERENCE`: Cook's hand (`@PERSON_REFERENCE`) pouring hot spiced ghee from a small hammered brass tadka pan.
- `@PRODUCT_REFERENCE`: Hot golden ghee (`@PRODUCT_REFERENCE`) popping with cumin seeds, black mustard seeds, dried red chilies, and glossy curry leaves.
- `@LOCATION_REFERENCE`: Warm brass bowl of creamy yellow dal resting on dark slate (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Cook's hand (`@PERSON_REFERENCE`) pouring hot spiced ghee from a small hammered brass tadka pan)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm brass bowl of creamy yellow dal resting on dark slate (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hot golden ghee (`@PRODUCT_REFERENCE`) popping with cumin seeds, black mustard seeds, dried red chilies, and glossy curry leaves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of cumin, mustard seeds, red chilies, and curry leaves sizzling briskly inside the brass tadka pan.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours the sizzling crimson-gold tadka smoothly across the warm dal surface.

## Main Production Prompt

### A. Video Objective
Capture the crackling auditory and visual magic of traditional Indian tempering.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Cook's hand (`@PERSON_REFERENCE`) pouring hot spiced ghee from a small hammered brass tadka pan preparing/serving Hot golden ghee (`@PRODUCT_REFERENCE`) popping with cumin seeds, black mustard seeds, dried red chilies, and glossy curry leaves.

### D. Environment, Physical Geography & Prop Continuity
Warm brass bowl of creamy yellow dal resting on dark slate (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bowl rim height, 24fps.

### F. Lighting
Warm 3800K kitchen light catching golden ghee ripples and crisp red chilies.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of cumin, mustard seeds, red chilies, and curry leaves sizzling briskly inside the brass tadka pan.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours the sizzling crimson-gold tadka smoothly across the warm dal surface.

### H. Audio
Crisp popping mustard seeds and rich buttery tadka sizzle. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt black bitter spices, watery pale soup, plastic bowls, or distorted fingers.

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
