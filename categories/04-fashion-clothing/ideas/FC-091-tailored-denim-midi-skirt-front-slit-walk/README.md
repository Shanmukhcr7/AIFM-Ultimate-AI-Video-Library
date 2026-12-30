# FC-091: The Indigo Raw-Denim Front-Slit Midi Skirt Stride

Category: Fashion and Clothing Advertisements
Subcategory: Modern Denim & Womenswear
Concept ID: FC-091
Target Audience: Everyday fashion & denim shoppers aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking briskly along a sunlit brick sidewalk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` showcases the effortless walking stride enabled by the clean center-front slit of a deep-indigo column denim midi skirt (`@PRODUCT_REFERENCE`).

## Creative Objective

Show structured denim column lines with comfortable unrestricted stride.

## Why This Concept Works

Center-front slit denim midi skirts solve stiffness while looking sharply modern over ankle boots.

## Visual Hook

Low waist-to-ankle stride—a clean center-front walking slit parts structured deep-indigo denim smoothly over espresso ankle boots.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a tucked crisp white cotton tee and espresso leather ankle boots.
- `@PRODUCT_REFERENCE`: Structured deep-indigo 12oz cotton denim column midi skirt (`@PRODUCT_REFERENCE`) with clean center-front walking slit and tobacco contrast stitching.
- `@LOCATION_REFERENCE`: Sunlit urban brick loft sidewalk (`@LOCATION_REFERENCE`) in crisp afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a tucked crisp white cotton tee and espresso leather ankle boots)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit urban brick loft sidewalk (`@LOCATION_REFERENCE`) in crisp afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Structured deep-indigo 12oz cotton denim column midi skirt (`@PRODUCT_REFERENCE`) with clean center-front walking slit and tobacco contrast stitching)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` strides forward wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the clean center-front slit opens smoothly with each step, revealing sleek espresso leather ankle boots.

## Main Production Prompt

### A. Video Objective
Show structured denim column lines with comfortable unrestricted stride.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a tucked crisp white cotton tee and espresso leather ankle boots wearing/styling Structured deep-indigo 12oz cotton denim column midi skirt (`@PRODUCT_REFERENCE`) with clean center-front walking slit and tobacco contrast stitching.

### D. Environment, Physical Geography & Prop Continuity
Sunlit urban brick loft sidewalk (`@LOCATION_REFERENCE`) in crisp afternoon light. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking backward at waist-to-boot height, 24fps.

### F. Lighting
Warm afternoon street sunlight (4700K) catching deep indigo twill and tobacco contrast stitching.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` strides forward wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the clean center-front slit opens smoothly with each step, revealing sleek espresso leather ankle boots.

### H. Audio
Crisp heavyweight indigo denim swish, solid leather boot steps on brick sidewalk, and quiet afternoon street air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid ragged shredded hems, shiny thin stretch jegging fabric, extra slits, or distorted boots.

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
