# AV-006: The Matte-Sage Compact City EV Tight-Alley Pivot

Category: Automobile and Vehicle Commercials
Subcategory: Urban Compact & City Cars
Concept ID: AV-006
Target Audience: Young urban professionals and first-time EV city drivers aged 22–38
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a sunlit narrow café street (`@LOCATION_REFERENCE`), a geometric matte-sage compact EV (`@PRODUCT_REFERENCE`) turns its front wheels sharply and glides smoothly into a tight parallel cobblestone curb spot with clean clearance.

## Creative Objective

Sell effortless urban maneuverability and approachable modern EV personality.

## Why This Concept Works

Every city driver relates to tight parallel parking; making a compact EV look nimble and cheerful wins instant shares.

## Visual Hook

A compact matte-sage city EV glides smoothly into a tight sunlit cobblestone curb spot in one effortless turn.

## Required References

- `@PRODUCT_REFERENCE`: Playful geometric matte-sage compact city electric hatchback (`@PRODUCT_REFERENCE`) with pixel-style LED daytime lamps and flush satin-black wheel arches.
- `@LOCATION_REFERENCE`: Charming sunlit narrow European café street (`@LOCATION_REFERENCE`) with cobblestone curb and warm terracotta planters.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/vehicle-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Charming sunlit narrow European café street (`@LOCATION_REFERENCE`) with cobblestone curb and warm terracotta planters)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Playful geometric matte-sage compact city electric hatchback (`@PRODUCT_REFERENCE`) with pixel-style LED daytime lamps and flush satin-black wheel arches)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Elevated 35mm street angle as `@PRODUCT_REFERENCE` approaches a tight curb gap beside terracotta planters with front wheels turning smoothly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` settles cleanly parallel within inches of the cobblestone curb and stops smoothly.

## Main Production Prompt

### A. Video Objective
Sell effortless urban maneuverability and approachable modern EV personality.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Playful geometric matte-sage compact city electric hatchback (`@PRODUCT_REFERENCE`) with pixel-style LED daytime lamps and flush satin-black wheel arches.

### D. Environment, Physical Geography & Prop Continuity
Charming sunlit narrow European café street (`@LOCATION_REFERENCE`) with cobblestone curb and warm terracotta planters. Fixed spatial positions throughout.

### E. Cinematography
35mm elevated curb-side cinema lens on smooth gimbal, 24fps.

### F. Lighting
Bright warm morning café sunlight (4800K) casting crisp leafy shadows over cobblestones and matte-sage paint.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Elevated 35mm street angle as `@PRODUCT_REFERENCE` approaches a tight curb gap beside terracotta planters with front wheels turning smoothly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` settles cleanly parallel within inches of the cobblestone curb and stops smoothly.

### H. Audio
Soft rubber tire scrub on stone cobbles, gentle pedestrian-alert EV hum, and quiet morning café street ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid scraping planters, warped turning wheels, garbled license plates, or jerky teleporting car.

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

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
