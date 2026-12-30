# AV-020: The Glass-Canopy Electric Campus Shuttle Rain Glide

Category: Automobile and Vehicle Commercials
Subcategory: Future Mobility & Transit
Concept ID: AV-020
Target Audience: Urban planners, architecture fans, and mobility innovators aged 24–55
Recommended Platform: LinkedIn Video / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Across a rain-washed architectural university plaza (`@LOCATION_REFERENCE`), a symmetrical glass-canopy electric shuttle pod (`@PRODUCT_REFERENCE`) glides smoothly past silver-birch trees and slows softly beside a covered boarding canopy.

## Creative Objective

Visualize calm, human-centered future urban transit without dystopian sci-fi clichés.

## Why This Concept Works

Soft natural architectural daylight makes autonomous transit feel warm, safe, and real today.

## Visual Hook

A serene glass-and-alabaster electric transit pod glides silently across wet plaza pavers with zero driver cabin or engine noise.

## Required References

- `@PRODUCT_REFERENCE`: Symmetrical rounded matte-alabaster & smoked-glass autonomous electric campus shuttle pod (`@PRODUCT_REFERENCE`) with subtle amber perimeter indicator bar.
- `@LOCATION_REFERENCE`: Rain-slicked minimalist university innovation plaza (`@LOCATION_REFERENCE`) lined with glass pavilions and manicured silver-birch trees.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Rain-slicked minimalist university innovation plaza (`@LOCATION_REFERENCE`) lined with glass pavilions and manicured silver-birch trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Symmetrical rounded matte-alabaster & smoked-glass autonomous electric campus shuttle pod (`@PRODUCT_REFERENCE`) with subtle amber perimeter indicator bar)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 35mm lateral tracking shot as `@PRODUCT_REFERENCE` glides quietly left-to-right across wet granite plaza pavers.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` decelerates smoothly to a gentle stop beside the covered timber boarding canopy as its amber indicator bar pulses softly.

## Main Production Prompt

### A. Video Objective
Visualize calm, human-centered future urban transit without dystopian sci-fi clichés.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Symmetrical rounded matte-alabaster & smoked-glass autonomous electric campus shuttle pod (`@PRODUCT_REFERENCE`) with subtle amber perimeter indicator bar.

### D. Environment, Physical Geography & Prop Continuity
Rain-slicked minimalist university innovation plaza (`@LOCATION_REFERENCE`) lined with glass pavilions and manicured silver-birch trees. Fixed spatial positions throughout.

### E. Cinematography
35mm architectural tracking lens on smooth lateral dolly, 24fps.

### F. Lighting
Soft overcast rainy plaza daylight (5800K) reflecting silver birch trees across smoked glass canopy.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 35mm lateral tracking shot as `@PRODUCT_REFERENCE` glides quietly left-to-right across wet granite plaza pavers.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` decelerates smoothly to a gentle stop beside the covered timber boarding canopy as its amber indicator bar pulses softly.

### H. Audio
Whisper-quiet rubber tire roll on wet granite, subtle soft chime arrival tone, and gentle rain ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cyberpunk neon overload, crooked wheels, garbled destination LED text, or floating pod.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
