# SE-035: The Titanium Bone-Conduction Headphones Dawn Track Run

Category: Smartphone and Electronics Advertisements
Subcategory: Audio & Sports Wearables
Concept ID: SE-035
Target Audience: Marathoners, cyclists, and urban runners aged 20–45
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At cool blue dawn on a damp running track (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pauses briefly to tap the temple of open-ear bone-conduction headphones (`@PRODUCT_REFERENCE`) before sprinting forward smoothly.

## Creative Objective

Show open-ear situational safety, sweat/rain resistance, and bounce-free fit.

## Why This Concept Works

Open-ear framing visually proves runners can hear traffic and surroundings while locked in motion.

## Visual Hook

Macro side profile shows water droplets beaded on open-ear titanium transducers as the runner accelerates cleanly down a misty dawn track.

## Required References

- `@PERSON_REFERENCE`: Distance runner (`@PERSON_REFERENCE`) wearing a fitted charcoal technical running singlet and open-ear wrap headphones.
- `@PRODUCT_REFERENCE`: Featherweight matte-slate titanium wrap-around bone-conduction headphones (`@PRODUCT_REFERENCE`) resting cleanly ahead of the ear canal.
- `@LOCATION_REFERENCE`: Wet red-clay stadium running track at cool blue dawn (`@LOCATION_REFERENCE`) with faint morning mist rising.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Distance runner (`@PERSON_REFERENCE`) wearing a fitted charcoal technical running singlet and open-ear wrap headphones)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Wet red-clay stadium running track at cool blue dawn (`@LOCATION_REFERENCE`) with faint morning mist rising)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Featherweight matte-slate titanium wrap-around bone-conduction headphones (`@PRODUCT_REFERENCE`) resting cleanly ahead of the ear canal)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Tight side-profile 50mm shot as `@PERSON_REFERENCE` taps the slim cheek transducer of `@PRODUCT_REFERENCE` beaded with fine morning mist.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` launches into a smooth, steady stride down the damp red track as the gimbal tracks alongside with zero headphone bounce.

## Main Production Prompt

### A. Video Objective
Show open-ear situational safety, sweat/rain resistance, and bounce-free fit.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Distance runner (`@PERSON_REFERENCE`) wearing a fitted charcoal technical running singlet and open-ear wrap headphones interacting naturally with Featherweight matte-slate titanium wrap-around bone-conduction headphones (`@PRODUCT_REFERENCE`) resting cleanly ahead of the ear canal.

### D. Environment, Physical Geography & Prop Continuity
Wet red-clay stadium running track at cool blue dawn (`@LOCATION_REFERENCE`) with faint morning mist rising. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking side profile at 24fps, smooth lateral run-alongside pace.

### F. Lighting
Cool blue-hour dawn ambient (6400K) with crisp stadium floodlight rim tracing wet track and titanium band.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Tight side-profile 50mm shot as `@PERSON_REFERENCE` taps the slim cheek transducer of `@PRODUCT_REFERENCE` beaded with fine morning mist.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` launches into a smooth, steady stride down the damp red track as the gimbal tracks alongside with zero headphone bounce.

### H. Audio
Crisp rhythmic running shoe strikes on wet track surface, steady athlete breathing, and cool morning breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid headphones slipping off ears, extra straps, deformed ear anatomy, or flickering mist.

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
