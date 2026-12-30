# SE-010: The Compact GaN 100W Travel Charger Minimalist Desk Reveal

Category: Smartphone and Electronics Advertisements
Subcategory: Chargers & Power Tech
Concept ID: SE-010
Target Audience: Business travelers, digital nomads, and multi-device commuters aged 22–50
Recommended Platform: TikTok / YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing cleanly on a pale limestone architectural surface (`@LOCATION_REFERENCE`), a tiny matte-charcoal 100W GaN 3-port USB-C wall charger (`@PRODUCT_REFERENCE`, prongs folded neatly inside, zero messy cords plugged in) sits beside a standard reference object silhouette to showcase miniature high-power density.

## Creative Objective

Highlight pocket-sized Gallium Nitride engineering and clean 3-port USB-C layout.

## Why This Concept Works

Travelers hate carrying three bulky laptop power bricks. Clean architectural macro lighting elevates a utilitarian charger into luxury tech.

## Visual Hook

Macro glide reveals three crisp precision-milled USB-C ports stacked inside a palm-sized matte cube.

## Required References

- `@PRODUCT_REFERENCE`: Palm-sized matte-charcoal 100W GaN travel charger cube with three stacked USB-C ports and folded prongs.
- `@LOCATION_REFERENCE`: Minimalist pale limestone surface with warm morning sunlight and clean architectural shadow geometry.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist pale limestone surface with warm morning sunlight and clean architectural shadow geometry)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized matte-charcoal 100W GaN travel charger cube with three stacked USB-C ports and folded prongs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro glide across the chamfered matte-charcoal body onto the three precision USB-C port cutouts.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth pull-back revealing the compact cube centered in crisp diagonal morning light.

## Main Production Prompt

### A. Video Objective
Highlight pocket-sized Gallium Nitride engineering and clean 3-port USB-C layout.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Palm-sized matte-charcoal 100W GaN travel charger cube with three stacked USB-C ports and folded prongs.

### D. Environment, Physical Geography & Prop Continuity
Minimalist pale limestone surface with warm morning sunlight and clean architectural shadow geometry. Fixed spatial positions throughout.

### E. Cinematography
85mm macro cinema lens on a motorized slider, 24fps.

### F. Lighting
Crisp directional morning sunlight from camera-left casting a sharp architectural shadow to camera-right.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro glide across the chamfered matte-charcoal body onto the three precision USB-C port cutouts.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth pull-back revealing the compact cube centered in crisp diagonal morning light.

### H. Audio
Clean minimalist studio room tone. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dangling power cords, distorted USB-C port shapes, melting plastic corners, or garbled wattage print.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
