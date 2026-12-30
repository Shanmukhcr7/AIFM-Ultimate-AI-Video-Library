# SE-005: The Mirrorless Cinema Camera Weather-Sealed Body Macro

Category: Smartphone and Electronics Advertisements
Subcategory: Cameras & Optics
Concept ID: SE-005
Target Audience: Filmmakers, wedding videographers, and hybrid shooters aged 22–50
Recommended Platform: YouTube / Instagram Reels / Commercial Broadcast (16:9)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Resting solidly on dark wet volcanic rock (`@LOCATION_REFERENCE`), a compact matte-black full-frame mirrorless cinema camera fitted with a 35mm prime lens (`@PRODUCT_REFERENCE`) sits motionless as fine cool mist droplets cling to its weather-sealed magnesium-alloy dials and multi-coated front glass element.

## Creative Objective

Communicate rugged weather-sealed reliability and optical glass precision.

## Why This Concept Works

Creators trust cameras proven in harsh weather. Fine stationary droplets on multi-coated green/magenta lens glass look unmistakably cinematic.

## Visual Hook

Macro push-in into the deep green-and-magenta anti-reflective coating of the 35mm front glass element beaded with fine mist.

## Required References

- `@PRODUCT_REFERENCE`: Matte-black magnesium-alloy mirrorless cinema camera with knurled exposure dials and a 35mm f/1.4 prime lens.
- `@LOCATION_REFERENCE`: Dark wet basalt volcanic rock surface in cool overcast studio atmosphere with zero background clutter.

## Expected Production Requirements

- 16:9 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark wet basalt volcanic rock surface in cool overcast studio atmosphere with zero background clutter)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black magnesium-alloy mirrorless cinema camera with knurled exposure dials and a 35mm f/1.4 prime lens)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Slow 85mm macro push-in across the knurled top dials and textured grip toward the multi-coated front lens element.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, controlled arc to a bold front-three-quarter hero silhouette on the dark stone.

## Main Production Prompt

### A. Video Objective
Communicate rugged weather-sealed reliability and optical glass precision.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 16:9 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Matte-black magnesium-alloy mirrorless cinema camera with knurled exposure dials and a 35mm f/1.4 prime lens.

### D. Environment, Physical Geography & Prop Continuity
Dark wet basalt volcanic rock surface in cool overcast studio atmosphere with zero background clutter. Fixed spatial positions throughout.

### E. Cinematography
85mm macro cinema lens, motorized precision slider/arc, 24fps.

### F. Lighting
Cool overcast overhead softbox key light with crisp cyan-white rim light along the camera body edges.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Slow 85mm macro push-in across the knurled top dials and textured grip toward the multi-coated front lens element.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, controlled arc to a bold front-three-quarter hero silhouette on the dark stone.

### H. Audio
Atmospheric quiet studio foley: subtle crisp mechanical shutter click at 6.5s and quiet ambient room tone. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled dial numbers, lens barrel warping, distorted front glass reflections, or floating water droplets.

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

- **Aspect Ratio:** 16:9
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
