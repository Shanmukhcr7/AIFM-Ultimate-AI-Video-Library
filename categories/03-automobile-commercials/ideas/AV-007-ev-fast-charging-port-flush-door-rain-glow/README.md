# AV-007: The Motorized EV Charge-Port Rain-Night Click

Category: Automobile and Vehicle Commercials
Subcategory: EV Technology & Charging
Concept ID: AV-007
Target Audience: EV shoppers and tech-forward drivers aged 24–50
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Beneath a clean modern charging canopy on a rainy night (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps a flush pearl-white EV fender (`@PRODUCT_REFERENCE`), watches the motorized port door glide open, and seats the heavy DC fast-charge plug cleanly.

## Creative Objective

Show weatherproof charging simplicity and futuristic bodywork integration.

## Why This Concept Works

Demystifying rainy-night DC fast charging with crisp motorized engineering reassures hesitant EV buyers.

## Visual Hook

A seamless painted fender panel glides inward silently at a rainy night charger—revealing an illuminated cyan-white charge ring.

## Required References

- `@PERSON_REFERENCE`: Driver's hand (`@PERSON_REFERENCE`) wearing a clean charcoal waterproof jacket cuff.
- `@PRODUCT_REFERENCE`: Sculpted pearl-white EV rear fender (`@PRODUCT_REFERENCE`) with motorized flush charge-port door and illuminated cyan-white CCS fast-charge ring.
- `@LOCATION_REFERENCE`: Clean modern covered fast-charging canopy at rainy night (`@LOCATION_REFERENCE`) with wet asphalt reflections.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver's hand (`@PERSON_REFERENCE`) wearing a clean charcoal waterproof jacket cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean modern covered fast-charging canopy at rainy night (`@LOCATION_REFERENCE`) with wet asphalt reflections)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted pearl-white EV rear fender (`@PRODUCT_REFERENCE`) with motorized flush charge-port door and illuminated cyan-white CCS fast-charge ring)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` taps the flush panel on `@PRODUCT_REFERENCE` and the motorized charge door glides smoothly inward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` aligns and pushes the ergonomic matte-black DC plug cleanly into `@PRODUCT_REFERENCE` until it clicks locked.

## Main Production Prompt

### A. Video Objective
Show weatherproof charging simplicity and futuristic bodywork integration.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver's hand (`@PERSON_REFERENCE`) wearing a clean charcoal waterproof jacket cuff interacting naturally with Sculpted pearl-white EV rear fender (`@PRODUCT_REFERENCE`) with motorized flush charge-port door and illuminated cyan-white CCS fast-charge ring.

### D. Environment, Physical Geography & Prop Continuity
Clean modern covered fast-charging canopy at rainy night (`@LOCATION_REFERENCE`) with wet asphalt reflections. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at fender height, 24fps, crisp raindrop highlights.

### F. Lighting
Cool overhead canopy LED (5600K) + soft cyan-white charge-ring glow against wet night reflections.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` taps the flush panel on `@PRODUCT_REFERENCE` and the motorized charge door glides smoothly inward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` aligns and pushes the ergonomic matte-black DC plug cleanly into `@PRODUCT_REFERENCE` until it clicks locked.

### H. Audio
Whisper-quiet motorized door slide, solid high-voltage lock click, and gentle rain on canopy roof. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid electric sparks, garbled charger kiosk numbers, crooked door panel, or distorted fingers.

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
