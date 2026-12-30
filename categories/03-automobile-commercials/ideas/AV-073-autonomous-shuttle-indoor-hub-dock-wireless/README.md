# AV-073: The Wireless Inductive EV Floor Pad Alignment

Category: Automobile and Vehicle Commercials
Subcategory: EV Charging & Future Infrastructure
Concept ID: AV-073
Target Audience: EV early adopters and smart-garage builders aged 26–55
Recommended Platform: YouTube Shorts / LinkedIn Video (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Rolling quietly into a spotless modern home garage (`@LOCATION_REFERENCE`), a pearl-silver electric sedan pauses gently above a flush inductive floor pad (`@PRODUCT_REFERENCE`), awakening a calm soft cyan charging halo.

## Creative Objective

Visualize effortless cable-free wireless EV home charging.

## Why This Concept Works

Eliminating bulky charging cords entirely makes home EV ownership feel genuinely effortless.

## Visual Hook

Zero cables, zero plugs—a sleek electric sedan noses quietly over a flush floor pad as a soft cyan halo confirms wireless charging.

## Required References

- `@PRODUCT_REFERENCE`: Low-profile matte-slate inductive wireless EV floor charging pad (`@PRODUCT_REFERENCE`) with soft cyan status edge recessed flush into clean concrete.
- `@LOCATION_REFERENCE`: Minimalist bright modern home garage (`@LOCATION_REFERENCE`) with polished grey concrete floor and warm oak storage cabinetry.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist bright modern home garage (`@LOCATION_REFERENCE`) with polished grey concrete floor and warm oak storage cabinetry)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Low-profile matte-slate inductive wireless EV floor charging pad (`@PRODUCT_REFERENCE`) with soft cyan status edge recessed flush into clean concrete)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 35mm floor shot showing `@PRODUCT_REFERENCE` recessed cleanly in polished grey concrete as front EV tires roll slowly into frame.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the sedan stops smoothly centered over `@PRODUCT_REFERENCE` as its subtle cyan perimeter glow illuminates softly.

## Main Production Prompt

### A. Video Objective
Visualize effortless cable-free wireless EV home charging.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Low-profile matte-slate inductive wireless EV floor charging pad (`@PRODUCT_REFERENCE`) with soft cyan status edge recessed flush into clean concrete.

### D. Environment, Physical Geography & Prop Continuity
Minimalist bright modern home garage (`@LOCATION_REFERENCE`) with polished grey concrete floor and warm oak storage cabinetry. Fixed spatial positions throughout.

### E. Cinematography
35mm low floor-level tripod slider pushing gently toward the front bumper and pad, 24fps.

### F. Lighting
Clean neutral 5000K overhead garage strips + soft cyan inductive pad edge glow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 35mm floor shot showing `@PRODUCT_REFERENCE` recessed cleanly in polished grey concrete as front EV tires roll slowly into frame.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the sedan stops smoothly centered over `@PRODUCT_REFERENCE` as its subtle cyan perimeter glow illuminates softly.

### H. Audio
Soft rubber tire whisper on polished concrete, subtle confirmation chime pip, and calm garage stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid electric lightning arcs, garbled floor text, crooked wheels, or messy garage clutter.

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
