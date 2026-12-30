# SE-081: The Flush Stem-Integrated E-Bike Cockpit Dawn Ride

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Mobility & E-Tech
Concept ID: SE-081
Target Audience: Urban commuters and minimalist e-bike buyers aged 24–50
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Rolling smoothly down a damp dawn city bike lane (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps the integrated thumb button beside a flush stem-mounted glass cockpit (`@PRODUCT_REFERENCE`) with zero exposed wires.

## Creative Objective

Show clean smartphone-grade industrial design integrated into urban e-mobility.

## Why This Concept Works

Hiding messy wires inside a flush glass stem elevates an e-bike into sleek consumer electronics.

## Visual Hook

Close-up of a sleek zero-cable handlebar stem with flush dark glass inlay gliding smoothly through dawn city reflections.

## Required References

- `@PERSON_REFERENCE`: Urban commuter (`@PERSON_REFERENCE`) wearing a tailored slate waterproof cycling trench and minimalist helmet.
- `@PRODUCT_REFERENCE`: Matte-obsidian minimalist urban commuter e-bike cockpit (`@PRODUCT_REFERENCE`) with flush glass-inlay stem display (dark/off) and internal cable routing.
- `@LOCATION_REFERENCE`: Clean wet dawn city bike lane (`@LOCATION_REFERENCE`) lined with modern glass architecture and warm streetlamp reflections.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Urban commuter (`@PERSON_REFERENCE`) wearing a tailored slate waterproof cycling trench and minimalist helmet)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean wet dawn city bike lane (`@LOCATION_REFERENCE`) lined with modern glass architecture and warm streetlamp reflections)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-obsidian minimalist urban commuter e-bike cockpit (`@PRODUCT_REFERENCE`) with flush glass-inlay stem display (dark/off) and internal cable routing)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm cockpit tracking shot looking down across the sleek wire-free matte handlebar and flush dark glass stem of `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE`'s thumb taps the subtle knurled assist button cleanly as the rider accelerates smoothly along the quiet dawn lane.

## Main Production Prompt

### A. Video Objective
Show clean smartphone-grade industrial design integrated into urban e-mobility.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Urban commuter (`@PERSON_REFERENCE`) wearing a tailored slate waterproof cycling trench and minimalist helmet interacting naturally with Matte-obsidian minimalist urban commuter e-bike cockpit (`@PRODUCT_REFERENCE`) with flush glass-inlay stem display (dark/off) and internal cable routing.

### D. Environment, Physical Geography & Prop Continuity
Clean wet dawn city bike lane (`@LOCATION_REFERENCE`) lined with modern glass architecture and warm streetlamp reflections. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking shot hovering smoothly above the handlebar cockpit at 24fps.

### F. Lighting
Cool blue dawn sky reflections (6200K) contrasting with warm golden streetlamp highlights on wet asphalt.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm cockpit tracking shot looking down across the sleek wire-free matte handlebar and flush dark glass stem of `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE`'s thumb taps the subtle knurled assist button cleanly as the rider accelerates smoothly along the quiet dawn lane.

### H. Audio
Whisper-quiet electric hub hum, crisp rubber tire roll on damp asphalt, and cool morning city air. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid tangled brake cables, garbled fake speed numbers on stem, wobbly handlebars, or distorted hands.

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
- **Duration:** 15 seconds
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
