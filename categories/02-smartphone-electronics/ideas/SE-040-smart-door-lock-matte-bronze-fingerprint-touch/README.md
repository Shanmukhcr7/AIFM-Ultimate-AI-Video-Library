# SE-040: The Matte-Bronze Smart Door Lock Twilight Entry

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home Security
Concept ID: SE-040
Target Audience: Homeowners, apartment upgraders, and architectural designers aged 26–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Arriving home at twilight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rests their thumb smoothly onto the recessed sensor of a matte-bronze smart lock (`@PRODUCT_REFERENCE`), watches the subtle white status ring pulse once, and pushes the walnut door open.

## Creative Objective

Blend high-security keyless convenience with architectural front-door hardware design.

## Why This Concept Works

Keyless entry shown in a calm, relatable evening arrival feels immediately natural and desirable.

## Visual Hook

A thumb touches a recessed bronze sensor at twilight—triggering a crisp deadbolt glide and smooth door swing.

## Required References

- `@PERSON_REFERENCE`: Homeowner (`@PERSON_REFERENCE`) wearing a tailored charcoal wool coat holding a canvas tote.
- `@PRODUCT_REFERENCE`: Minimalist vertical matte-bronze smart deadbolt lock (`@PRODUCT_REFERENCE`) with recessed top thumb-print sensor and concealed lever.
- `@LOCATION_REFERENCE`: Modern dark-stained walnut front entryway door (`@LOCATION_REFERENCE`) lit by a warm twilight porch sconce.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Homeowner (`@PERSON_REFERENCE`) wearing a tailored charcoal wool coat holding a canvas tote)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Modern dark-stained walnut front entryway door (`@LOCATION_REFERENCE`) lit by a warm twilight porch sconce)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist vertical matte-bronze smart deadbolt lock (`@PRODUCT_REFERENCE`) with recessed top thumb-print sensor and concealed lever)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` steps up to the dark walnut door and presses their thumb cleanly onto the top sensor of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a tiny subtle warm-white indicator blinks once on `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE` depresses the bronze lever and pushes the door inward.

## Main Production Prompt

### A. Video Objective
Blend high-security keyless convenience with architectural front-door hardware design.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Homeowner (`@PERSON_REFERENCE`) wearing a tailored charcoal wool coat holding a canvas tote interacting naturally with Minimalist vertical matte-bronze smart deadbolt lock (`@PRODUCT_REFERENCE`) with recessed top thumb-print sensor and concealed lever.

### D. Environment, Physical Geography & Prop Continuity
Modern dark-stained walnut front entryway door (`@LOCATION_REFERENCE`) lit by a warm twilight porch sconce. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at door-handle height, 24fps, slight smooth push-in.

### F. Lighting
Warm 3000K porch sconce key from above-left contrasting against cool blue twilight ambient.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` steps up to the dark walnut door and presses their thumb cleanly onto the top sensor of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a tiny subtle warm-white indicator blinks once on `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE` depresses the bronze lever and pushes the door inward.

### H. Audio
Crisp motorized deadbolt unlock whir, solid brass latch click, and gentle evening porch breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid glowing keypad numbers, crooked door frame, extra locks, or distorted thumb.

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
