# FC-015: The Matte-Black Baffle Down Puffer Alpine Loft

Category: Fashion and Clothing Advertisements
Subcategory: Winter Outerwear & Down
Concept ID: FC-015
Target Audience: Cold-weather urban commuters and ski travelers aged 20–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a snowy alpine village bridge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` fastens the matte snap closures down the front of a high-loft obsidian puffer (`@PRODUCT_REFERENCE`) and tucks their chin warmly into the tall down collar.

## Creative Objective

Communicate cloud-like thermal loft and matte-ripstop snow resistance.

## Why This Concept Works

Soft snowflakes resting visibly on matte down baffles visually prove cold-weather insulation.

## Visual Hook

Fingertips press heavy matte snap closures down a plush high-loft puffer storm placket while fresh snow flakes rest cleanly on matte ripstop.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) wearing a clean cream knit beanie and charcoal scarf.
- `@PRODUCT_REFERENCE`: High-loft matte-obsidian ripstop goose-down puffer jacket (`@PRODUCT_REFERENCE`) with sculpted oversized baffles and matte snap storm placket.
- `@LOCATION_REFERENCE`: Crisp snow-covered alpine village wooden bridge during gentle snowfall (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) wearing a clean cream knit beanie and charcoal scarf)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp snow-covered alpine village wooden bridge during gentle snowfall (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (High-loft matte-obsidian ripstop goose-down puffer jacket (`@PRODUCT_REFERENCE`) with sculpted oversized baffles and matte snap storm placket)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium 50mm shot as `@PERSON_REFERENCE` snaps two matte closures cleanly along the storm placket of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tucks hands deep into the fleece-lined side pockets as snowflakes drift peacefully.

## Main Production Prompt

### A. Video Objective
Communicate cloud-like thermal loft and matte-ripstop snow resistance.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) wearing a clean cream knit beanie and charcoal scarf wearing/styling High-loft matte-obsidian ripstop goose-down puffer jacket (`@PRODUCT_REFERENCE`) with sculpted oversized baffles and matte snap storm placket.

### D. Environment, Physical Geography & Prop Continuity
Crisp snow-covered alpine village wooden bridge during gentle snowfall (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at chest height, 24fps, crisp falling snow bokeh.

### F. Lighting
Cool crisp snowy overcast daylight (6000K) catching matte ripstop micro-grid and fresh snowflakes.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium 50mm shot as `@PERSON_REFERENCE` snaps two matte closures cleanly along the storm placket of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tucks hands deep into the fleece-lined side pockets as snowflakes drift peacefully.

### H. Audio
Crisp metallic snap closures, soft lofty nylon baffle compression rustle, and quiet snowfall stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat deflated paper coat, shiny trash-bag plastic sheen, extra snaps, or distorted hands.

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
