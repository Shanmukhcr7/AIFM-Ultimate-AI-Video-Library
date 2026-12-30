# AV-059: The Tailored Cashmere-Trim Touring Boot Pull Cover

Category: Automobile and Vehicle Commercials
Subcategory: Luxury Touring & Craftsmanship
Concept ID: AV-059
Target Audience: Executive estate buyers and luxury road-trippers aged 32–62
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit country estate courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls a tailored leather-trimmed retractable cargo cover (`@PRODUCT_REFERENCE`) smoothly over tan weekender luggage until it locks neatly into the side channels.

## Creative Objective

Highlight obsessive rear-compartment finishing and discreet luggage security.

## Why This Concept Works

Luxury lives in the details buyers touch every weekend—smooth damped cargo covers and brushed aluminum rails.

## Visual Hook

Fingertips draw a tailored leather-trimmed tonneau cover smoothly across brushed-aluminum luggage rails until it clicks flush.

## Required References

- `@PERSON_REFERENCE`: Traveler's hand (`@PERSON_REFERENCE`) wearing a clean camel cashmere coat cuff.
- `@PRODUCT_REFERENCE`: Tailored charcoal woven-wool cargo load bay (`@PRODUCT_REFERENCE`) of a luxury touring estate with brushed-aluminum luggage rails and retractable leather-trimmed tonneau cover.
- `@LOCATION_REFERENCE`: Sunlit gravel country estate courtyard (`@LOCATION_REFERENCE`) beside stacked tan leather weekender bags.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler's hand (`@PERSON_REFERENCE`) wearing a clean camel cashmere coat cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit gravel country estate courtyard (`@LOCATION_REFERENCE`) beside stacked tan leather weekender bags)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tailored charcoal woven-wool cargo load bay (`@PRODUCT_REFERENCE`) of a luxury touring estate with brushed-aluminum luggage rails and retractable leather-trimmed tonneau cover)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm rear shot looking into `@PRODUCT_REFERENCE` framing neatly stowed tan leather weekender bags.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the leather-trimmed tonneau cover smoothly backward and seats both side pins cleanly into the channels.

## Main Production Prompt

### A. Video Objective
Highlight obsessive rear-compartment finishing and discreet luggage security.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Traveler's hand (`@PERSON_REFERENCE`) wearing a clean camel cashmere coat cuff interacting naturally with Tailored charcoal woven-wool cargo load bay (`@PRODUCT_REFERENCE`) of a luxury touring estate with brushed-aluminum luggage rails and retractable leather-trimmed tonneau cover.

### D. Environment, Physical Geography & Prop Continuity
Sunlit gravel country estate courtyard (`@LOCATION_REFERENCE`) beside stacked tan leather weekender bags. Fixed spatial positions throughout.

### E. Cinematography
50mm rear three-quarter cinema lens at cargo-sill height, 24fps.

### F. Lighting
Warm soft morning courtyard daylight (4900K) illuminating fine wool carpet and brushed aluminum.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm rear shot looking into `@PRODUCT_REFERENCE` framing neatly stowed tan leather weekender bags.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the leather-trimmed tonneau cover smoothly backward and seats both side pins cleanly into the channels.

### H. Audio
Silky damped spring-roller whisper, crisp side-channel latch click, and quiet morning countryside birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked snapping cover, extra luggage bags spawning, garbled trunk badges, or distorted fingers.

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
