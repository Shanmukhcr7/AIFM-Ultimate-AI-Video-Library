# AV-089: The Acoustic Cabin Night Cruise & Ambient Dash Glow

Category: Automobile and Vehicle Commercials
Subcategory: Cockpit Tech & Night Driving
Concept ID: AV-089
Target Audience: Executive sport-sedan buyers and tech enthusiasts aged 26–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising calmly down a rain-washed evening city boulevard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steers effortlessly inside a serene sport-sedan cockpit (`@PRODUCT_REFERENCE`) bathed in subtle recessed ambient light.

## Creative Objective

Sell nocturnal cabin tranquility and driver-centric ergonomic calm.

## Why This Concept Works

Calm night-drive POVs with restrained ambient lighting consistently earn high saves and late-night watch time.

## Visual Hook

Serene over-shoulder cockpit POV at night—soft ambient light strips wrap cleanly around dark leather as wet city bokeh glides silently past.

## Required References

- `@PERSON_REFERENCE`: Driver's hands (`@PERSON_REFERENCE`) resting relaxed at 9-and-3 on a clean leather steering wheel.
- `@PRODUCT_REFERENCE`: Minimalist nocturnal sport-sedan cockpit (`@PRODUCT_REFERENCE`) with soft recessed amber-to-ice-blue wrap-around ambient light strip and clean dark dash.
- `@LOCATION_REFERENCE`: Smooth wet downtown evening boulevard (`@LOCATION_REFERENCE`) gliding calmly past warm blurred city lights.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver's hands (`@PERSON_REFERENCE`) resting relaxed at 9-and-3 on a clean leather steering wheel)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Smooth wet downtown evening boulevard (`@LOCATION_REFERENCE`) gliding calmly past warm blurred city lights)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist nocturnal sport-sedan cockpit (`@PRODUCT_REFERENCE`) with soft recessed amber-to-ice-blue wrap-around ambient light strip and clean dark dash)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 35mm over-shoulder night POV framing `@PERSON_REFERENCE`'s calm hands on `@PRODUCT_REFERENCE` as warm city lights drift smoothly ahead.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` guides the sedan smoothly around a gentle wet avenue curve in whisper-quiet cabin stillness.

## Main Production Prompt

### A. Video Objective
Sell nocturnal cabin tranquility and driver-centric ergonomic calm.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver's hands (`@PERSON_REFERENCE`) resting relaxed at 9-and-3 on a clean leather steering wheel interacting naturally with Minimalist nocturnal sport-sedan cockpit (`@PRODUCT_REFERENCE`) with soft recessed amber-to-ice-blue wrap-around ambient light strip and clean dark dash.

### D. Environment, Physical Geography & Prop Continuity
Smooth wet downtown evening boulevard (`@LOCATION_REFERENCE`) gliding calmly past warm blurred city lights. Fixed spatial positions throughout.

### E. Cinematography
35mm over-shoulder interior cinema lens anchored steadily between front seats, 24fps.

### F. Lighting
Soft 3200K warm city bokeh gliding across windshield balanced with subtle recessed ice-blue dash light strip.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 35mm over-shoulder night POV framing `@PERSON_REFERENCE`'s calm hands on `@PRODUCT_REFERENCE` as warm city lights drift smoothly ahead.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` guides the sedan smoothly around a gentle wet avenue curve in whisper-quiet cabin stillness.

### H. Audio
Deep muffled acoustic-glass wet-tire hush and calm insulated cabin room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled glowing speedometer numbers, harsh blinding rainbow RGB strips, shaky camera, or extra steering wheels.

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
