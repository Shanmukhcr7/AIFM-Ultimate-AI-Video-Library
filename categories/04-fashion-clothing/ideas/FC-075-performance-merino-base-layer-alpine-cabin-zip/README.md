# FC-075: The Seamless Merino Quarter-Zip Ski Base Layer

Category: Fashion and Clothing Advertisements
Subcategory: Alpine Activewear & Base Layers
Concept ID: FC-075
Target Audience: Skiers, winter hikers, and outdoor athletes aged 20–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit timber ski chalet (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slips their thumbs cleanly through the articulated cuffs of a 250gsm merino quarter-zip base layer (`@PRODUCT_REFERENCE`) and pulls the smooth neck zip closed.

## Creative Objective

Highlight second-skin seamless alpine mobility and thumbhole wrist warmth.

## Why This Concept Works

Thumbhole cuff engagement + quarter-zip closure facing snowy peaks sells winter performance immediately.

## Visual Hook

Fingertips slide neatly through articulated merino thumbhole cuffs and zip up a warm seamless mock-neck collar facing snowy alpine slopes.

## Required References

- `@PERSON_REFERENCE`: Skier (`@PERSON_REFERENCE`) standing inside a sunlit timber ski chalet.
- `@PRODUCT_REFERENCE`: Body-mapped charcoal-and-slate seamless 250gsm merino-wool quarter-zip thermal base layer (`@PRODUCT_REFERENCE`) with articulated thumbhole cuffs.
- `@LOCATION_REFERENCE`: Warm timber ski-chalet window bench (`@LOCATION_REFERENCE`) looking out onto crisp snow-covered alpine slopes.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Skier (`@PERSON_REFERENCE`) standing inside a sunlit timber ski chalet)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm timber ski-chalet window bench (`@LOCATION_REFERENCE`) looking out onto crisp snow-covered alpine slopes)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Body-mapped charcoal-and-slate seamless 250gsm merino-wool quarter-zip thermal base layer (`@PRODUCT_REFERENCE`) with articulated thumbhole cuffs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` slides their thumbs smoothly into the articulated knit thumbhole cuffs of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the matte quarter-zip smoothly up the mock-neck collar facing snowy slopes outside.

## Main Production Prompt

### A. Video Objective
Highlight second-skin seamless alpine mobility and thumbhole wrist warmth.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Skier (`@PERSON_REFERENCE`) standing inside a sunlit timber ski chalet wearing/styling Body-mapped charcoal-and-slate seamless 250gsm merino-wool quarter-zip thermal base layer (`@PRODUCT_REFERENCE`) with articulated thumbhole cuffs.

### D. Environment, Physical Geography & Prop Continuity
Warm timber ski-chalet window bench (`@LOCATION_REFERENCE`) looking out onto crisp snow-covered alpine slopes. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at chest-and-cuff height, 24fps.

### F. Lighting
Bright crisp snowy alpine window daylight (5600K) bouncing warmly off timber chalet walls.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` slides their thumbs smoothly into the articulated knit thumbhole cuffs of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the matte quarter-zip smoothly up the mock-neck collar facing snowy slopes outside.

### H. Audio
Soft fine merino wool stretch, crisp subtle matte zipper zip-up, and quiet alpine chalet morning stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic compression shirt, garbled chest logos, crooked zipper, or distorted thumbs.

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

- **Formula:** `[CHARACTER/GARMENT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking garment drape, weave texture, and talent likeness before video generation prevents fabric morphing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Gimbal tracking or smooth motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/garment and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal lookbook variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form editorial fashion & luxury apparel commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
