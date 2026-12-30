# SE-052: The Rangefinder Mirrorless Camera Rainy Street Shutter

Category: Smartphone and Electronics Advertisements
Subcategory: Cameras & Optics
Concept ID: SE-052
Target Audience: Street photographers and hybrid creators aged 20–48
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing under a café awning along a wet evening cobblestone street (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` raises a compact silver-and-black rangefinder camera (`@PRODUCT_REFERENCE`), adjusts the manual aperture ring, and clicks the shutter smoothly.

## Creative Objective

Showcase tactile manual dials and compact weather-sealed street photography ergonomics.

## Why This Concept Works

Wet evening reflections combined with knurled mechanical shutter dials appeal directly to purist photographers.

## Visual Hook

Macro raindrops glisten on a silver rangefinder top-plate as a finger clicks the brass shutter release.

## Required References

- `@PERSON_REFERENCE`: Street photographer (`@PERSON_REFERENCE`) wearing a charcoal waxed-cotton jacket with brass camera strap lugs.
- `@PRODUCT_REFERENCE`: Compact silver-and-black leatherette rangefinder mirrorless camera (`@PRODUCT_REFERENCE`) with knurled anodized shutter dial and 35mm prime lens.
- `@LOCATION_REFERENCE`: Wet cobblestone evening street (`@LOCATION_REFERENCE`) reflecting warm café window bokeh and gentle drizzle.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Street photographer (`@PERSON_REFERENCE`) wearing a charcoal waxed-cotton jacket with brass camera strap lugs)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Wet cobblestone evening street (`@LOCATION_REFERENCE`) reflecting warm café window bokeh and gentle drizzle)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact silver-and-black leatherette rangefinder mirrorless camera (`@PRODUCT_REFERENCE`) with knurled anodized shutter dial and 35mm prime lens)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 50mm close-up as `@PERSON_REFERENCE` rotates the knurled aperture ring on `@PRODUCT_REFERENCE` beneath warm café window reflections.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` cleanly to eye level and depresses the brass shutter button softly.

## Main Production Prompt

### A. Video Objective
Showcase tactile manual dials and compact weather-sealed street photography ergonomics.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Street photographer (`@PERSON_REFERENCE`) wearing a charcoal waxed-cotton jacket with brass camera strap lugs interacting naturally with Compact silver-and-black leatherette rangefinder mirrorless camera (`@PRODUCT_REFERENCE`) with knurled anodized shutter dial and 35mm prime lens.

### D. Environment, Physical Geography & Prop Continuity
Wet cobblestone evening street (`@LOCATION_REFERENCE`) reflecting warm café window bokeh and gentle drizzle. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at 24fps, close-up over-shoulder transitioning to tight shutter dial macro.

### F. Lighting
Warm 3400K café window spill across wet cobblestones + cool blue evening drizzle rim light.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 50mm close-up as `@PERSON_REFERENCE` rotates the knurled aperture ring on `@PRODUCT_REFERENCE` beneath warm café window reflections.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` cleanly to eye level and depresses the brass shutter button softly.

### H. Audio
Crisp mechanical leaf-shutter click, soft aperture ring detent clicks, and gentle rain patter on awning. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid extra lens barrels, garbled dial markings, distorted fingers, or plastic sheen.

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

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
