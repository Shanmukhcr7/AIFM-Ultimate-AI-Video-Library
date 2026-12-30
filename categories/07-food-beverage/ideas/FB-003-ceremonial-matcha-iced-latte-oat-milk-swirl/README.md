# FB-003: The Iced Ceremonial Matcha Oat-Milk Glass Cascade

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee & Tea
Concept ID: FB-003
Target Audience: Café culture & specialty tea drinkers aged 18–42
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit travertine café counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours freshly whisked vibrant jade ceremonial matcha smoothly from a ceramic spouted bowl into iced ivory oat milk (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase luminous jade-on-ivory marbling contrast and refreshing iced café craft.

## Why This Concept Works

Matcha pouring into iced oat milk creates hypnotic slow liquid marbling clouds.

## Visual Hook

Vibrant jade ceremonial matcha pours slowly over crystal ice and creamy ivory oat milk—blooming into marbled green clouds.

## Required References

- `@PERSON_REFERENCE`: Barista's hand (`@PERSON_REFERENCE`) wearing a clean olive canvas apron sleeve.
- `@PRODUCT_REFERENCE`: Tall fluted clear glass (`@PRODUCT_REFERENCE`) packed with crystal ice cubes and creamy ivory oat milk receiving a vibrant jade ceremonial matcha pour.
- `@LOCATION_REFERENCE`: Sunlit minimalist travertine specialty café counter (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Barista's hand (`@PERSON_REFERENCE`) wearing a clean olive canvas apron sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist travertine specialty café counter (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tall fluted clear glass (`@PRODUCT_REFERENCE`) packed with crystal ice cubes and creamy ivory oat milk receiving a vibrant jade ceremonial matcha pour)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of crystal ice and creamy ivory oat milk sitting calmly inside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, vibrant jade matcha streams smoothly over the ice cubes, blooming into velvety green-and-ivory marbled ribbons.

## Main Production Prompt

### A. Video Objective
Showcase luminous jade-on-ivory marbling contrast and refreshing iced café craft.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Barista's hand (`@PERSON_REFERENCE`) wearing a clean olive canvas apron sleeve preparing/serving Tall fluted clear glass (`@PRODUCT_REFERENCE`) packed with crystal ice cubes and creamy ivory oat milk receiving a vibrant jade ceremonial matcha pour.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist travertine specialty café counter (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at glass rim height, 24fps.

### F. Lighting
Bright crisp morning window light (4900K) backlighting crystal ice and jade matcha clouds.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of crystal ice and creamy ivory oat milk sitting calmly inside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, vibrant jade matcha streams smoothly over the ice cubes, blooming into velvety green-and-ivory marbled ribbons.

### H. Audio
Crisp ice clink, gentle liquid pour stream, and quiet morning café ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid muddy olive-brown swamp water, plastic disposable cups, garbled café menu boards, or distorted fingers.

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
