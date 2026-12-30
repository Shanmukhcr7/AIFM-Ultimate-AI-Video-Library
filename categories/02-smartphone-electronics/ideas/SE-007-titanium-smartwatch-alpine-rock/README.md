# SE-007: The Rugged Titanium Smartwatch Alpine-Rock Macro

Category: Smartphone and Electronics Advertisements
Subcategory: Wearables & Smartwatches
Concept ID: SE-007
Target Audience: Trail runners, climbers, and outdoor athletes aged 22–50
Recommended Platform: YouTube Shorts / Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Resting on rugged dry granite stone (`@LOCATION_REFERENCE`), a rugged brushed-titanium adventure smartwatch with an orange action button and woven alpine-loop band (`@PRODUCT_REFERENCE`, showing a clean static minimalist dial) sits rock-solid under crisp mountain-morning sunlight.

## Creative Objective

Communicate extreme outdoor durability, sapphire glass clarity, and titanium lightness.

## Why This Concept Works

Contrasting brushed metal and bright orange hardware against rough granite stone sells ruggedness in 2 seconds.

## Visual Hook

Macro lens skims across rough grey granite texture straight into the bright anodized-orange action button and brushed titanium bezel.

## Required References

- `@PRODUCT_REFERENCE`: Rugged 49mm brushed-titanium adventure smartwatch with bright orange side button and olive woven alpine-loop strap.
- `@LOCATION_REFERENCE`: Textured natural grey alpine granite rock surface in crisp open morning daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Textured natural grey alpine granite rock surface in crisp open morning daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rugged 49mm brushed-titanium adventure smartwatch with bright orange side button and olive woven alpine-loop strap)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Extreme 85mm macro glide across the granite texture onto the bright orange crown guard and titanium bezel.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth pull-back revealing the full watch and woven alpine strap resting cleanly on the stone.

## Main Production Prompt

### A. Video Objective
Communicate extreme outdoor durability, sapphire glass clarity, and titanium lightness.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Rugged 49mm brushed-titanium adventure smartwatch with bright orange side button and olive woven alpine-loop strap.

### D. Environment, Physical Geography & Prop Continuity
Textured natural grey alpine granite rock surface in crisp open morning daylight. Fixed spatial positions throughout.

### E. Cinematography
85mm macro cinema lens on a motorized slider, 24fps.

### F. Lighting
Crisp high-altitude morning sunlight from camera-left with clean sky bounce fill.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Extreme 85mm macro glide across the granite texture onto the bright orange crown guard and titanium bezel.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth pull-back revealing the full watch and woven alpine strap resting cleanly on the stone.

### H. Audio
Subtle crisp outdoor mountain breeze room tone. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flickering or scrambling digital watch numbers, strap buckles morphing, or blurry granite textures.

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
