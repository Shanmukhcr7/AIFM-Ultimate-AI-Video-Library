# AV-023: The Aluminum Skateboard EV Platform Studio Reveal

Category: Automobile and Vehicle Commercials
Subcategory: EV Engineering & Architecture
Concept ID: AV-023
Target Audience: Automotive engineers, EV buyers, and tech investors aged 24–55
Recommended Platform: LinkedIn Video / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Centered inside a spotless light-grey engineering studio (`@LOCATION_REFERENCE`), a bare aluminum-and-carbon EV skateboard platform (`@PRODUCT_REFERENCE`) is revealed by an ultra-smooth 90-degree orbital camera sweep.

## Creative Objective

Communicate low center-of-gravity engineering clarity and structural battery packaging.

## Why This Concept Works

Bare engineering chassis beauty shots make complex EV architecture instantly understandable and impressive.

## Visual Hook

Smooth low-angle orbit around a bare machined EV skateboard chassis—revealing flat packaging and twin compact drive motors.

## Required References

- `@PRODUCT_REFERENCE`: Clean machined aluminum & carbon-cased flat EV skateboard chassis (`@PRODUCT_REFERENCE`) showing dual compact electric drive axles, coil-over dampers, and structural battery pack.
- `@LOCATION_REFERENCE`: Minimalist white-and-light-grey architectural engineering studio floor (`@LOCATION_REFERENCE`) with soft overhead light grid.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist white-and-light-grey architectural engineering studio floor (`@LOCATION_REFERENCE`) with soft overhead light grid)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean machined aluminum & carbon-cased flat EV skateboard chassis (`@PRODUCT_REFERENCE`) showing dual compact electric drive axles, coil-over dampers, and structural battery pack)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 35mm orbital sweep gliding past the front suspension wishbones and compact electric axle of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles into a clean elevated three-quarter engineering view showing the flat structural battery pack symmetry.

## Main Production Prompt

### A. Video Objective
Communicate low center-of-gravity engineering clarity and structural battery packaging.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Clean machined aluminum & carbon-cased flat EV skateboard chassis (`@PRODUCT_REFERENCE`) showing dual compact electric drive axles, coil-over dampers, and structural battery pack.

### D. Environment, Physical Geography & Prop Continuity
Minimalist white-and-light-grey architectural engineering studio floor (`@LOCATION_REFERENCE`) with soft overhead light grid. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema prime on smooth motorized orbital track, 24fps.

### F. Lighting
Clean overhead studio softbox grid (5400K) casting soft wrap reflections on machined aluminum and copper busbars.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 35mm orbital sweep gliding past the front suspension wishbones and compact electric axle of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles into a clean elevated three-quarter engineering view showing the flat structural battery pack symmetry.

### H. Audio
Clean quiet architectural studio room tone with subtle mechanical camera-dolly hush. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid floating detached suspension arms, glowing sci-fi blue plasma tubes, garbled part labels, or warped wheels.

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
