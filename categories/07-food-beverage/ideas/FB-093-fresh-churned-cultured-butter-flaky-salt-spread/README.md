# FB-093: The Whipped Cultured Sea-Salt Butter Curl & Warm Sourdough

Category: Food and Beverage Commercials
Subcategory: Artisan Bakery & Dairy
Concept ID: FB-093
Target Audience: Foodies and gourmet bakery guests aged 22–60
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit oak bistro table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` scoops velvety cultured butter (`@PRODUCT_REFERENCE`) and glides it across warm toasted sourdough, melting into crisp crumb.

## Creative Objective

Show luxurious creamy butter spreadability and flaky salt crunch.

## Why This Concept Works

Slow creamy butter spreading over crisp toast is universally soothing.

## Visual Hook

A butter knife sweeps velvety cultured sea-salt butter smoothly across warm toasted sourdough—melting gently into airy crumb.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) holding a clean brushed butter knife.
- `@PRODUCT_REFERENCE`: Velvety pale-gold whipped cultured butter (`@PRODUCT_REFERENCE`) speckled with crisp flaky sea salt spreading over warm toasted sourdough.
- `@LOCATION_REFERENCE`: Sunlit natural linen and oak bistro table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) holding a clean brushed butter knife)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit natural linen and oak bistro table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Velvety pale-gold whipped cultured butter (`@PRODUCT_REFERENCE`) speckled with crisp flaky sea salt spreading over warm toasted sourdough)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of warm golden toasted sourdough slice resting beside `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps creamy cultured butter smoothly across the crisp toast.

## Main Production Prompt

### A. Video Objective
Show luxurious creamy butter spreadability and flaky salt crunch.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) holding a clean brushed butter knife preparing/serving Velvety pale-gold whipped cultured butter (`@PRODUCT_REFERENCE`) speckled with crisp flaky sea salt spreading over warm toasted sourdough.

### D. Environment, Physical Geography & Prop Continuity
Sunlit natural linen and oak bistro table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at toast level, 24fps.

### F. Lighting
Soft 4600K morning daylight catching creamy butter sheen and salt crystals.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of warm golden toasted sourdough slice resting beside `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps creamy cultured butter smoothly across the crisp toast.

### H. Audio
Crisp butter-knife scrape over toasted sourdough crumb. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid hard crumbly cold margarine chunks, burnt black toast, plastic tubs, or distorted fingers.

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
