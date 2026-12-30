# SE-095: The Minimalist Matte Countertop Smart Hydroponic Bar

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home & Lifestyle Tech
Concept ID: SE-095
Target Audience: Apartment cooks, urban gardeners, and design buyers aged 25–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a modern kitchen stone counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps the brushed-aluminum top bar of a matte-chalk smart herb planter (`@PRODUCT_REFERENCE`), adjusting its height smoothly above vibrant green basil.

## Creative Objective

Elevate indoor smart hydroponics into clean modern kitchen architecture.

## Why This Concept Works

Replacing harsh purple grow-lights with warm full-spectrum architectural aluminum makes smart planters kitchen-worthy.

## Visual Hook

Fresh green basil leaves sway gently beneath a sleek brushed-aluminum architectural light bar on a quiet kitchen stone counter.

## Required References

- `@PERSON_REFERENCE`: Home cook's hand (`@PERSON_REFERENCE`) wearing a clean sage linen sleeve cuff.
- `@PRODUCT_REFERENCE`: Architectural matte-chalk countertop smart herb planter (`@PRODUCT_REFERENCE`) with brushed-aluminum telescoping light arm casting soft full-spectrum warm daylight over fresh basil leaves.
- `@LOCATION_REFERENCE`: Warm sunlit modern kitchen stone countertop (`@LOCATION_REFERENCE`) beside wooden cutting board and ceramic salt cellar.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Home cook's hand (`@PERSON_REFERENCE`) wearing a clean sage linen sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit modern kitchen stone countertop (`@LOCATION_REFERENCE`) beside wooden cutting board and ceramic salt cellar)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural matte-chalk countertop smart herb planter (`@PRODUCT_REFERENCE`) with brushed-aluminum telescoping light arm casting soft full-spectrum warm daylight over fresh basil leaves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm lateral glide past the ceramic salt cellar toward `@PRODUCT_REFERENCE` glowing warmly over vibrant green basil.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` enters frame and slides the telescoping aluminum arm cleanly upward by one inch before withdrawing.

## Main Production Prompt

### A. Video Objective
Elevate indoor smart hydroponics into clean modern kitchen architecture.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Home cook's hand (`@PERSON_REFERENCE`) wearing a clean sage linen sleeve cuff interacting naturally with Architectural matte-chalk countertop smart herb planter (`@PRODUCT_REFERENCE`) with brushed-aluminum telescoping light arm casting soft full-spectrum warm daylight over fresh basil leaves.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit modern kitchen stone countertop (`@LOCATION_REFERENCE`) beside wooden cutting board and ceramic salt cellar. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on smooth slow lateral slider, 24fps.

### F. Lighting
Soft morning kitchen window light (5000K) blended with warm natural full-spectrum LED wash from the planter arm.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm lateral glide past the ceramic salt cellar toward `@PRODUCT_REFERENCE` glowing warmly over vibrant green basil.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` enters frame and slides the telescoping aluminum arm cleanly upward by one inch before withdrawing.

### H. Audio
Silky anodized telescoping slide whisper and calm quiet morning kitchen ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh purple/pink sci-fi grow lights, wilting messy leaves, visible tangled cords, or distorted fingers.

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
