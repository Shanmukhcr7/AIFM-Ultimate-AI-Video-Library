# AV-012: The Carbon Active Aero Wing Hydraulic Rise in Mist

Category: Automobile and Vehicle Commercials
Subcategory: Aerodynamics & Supercars
Concept ID: AV-012
Target Audience: Supercar fans, aero engineers, and motorsport enthusiasts aged 18–45
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a dark matte wind-tunnel studio (`@LOCATION_REFERENCE`), a satin-carbon supercar rear decklid (`@PRODUCT_REFERENCE`) elevates its active aero wing cleanly on twin titanium struts as one smooth laminar mist ribbon curls across the airfoil.

## Creative Objective

Showcase active mechanical aerodynamics and carbon-weave craftsmanship.

## Why This Concept Works

Laminar mist curving smoothly over a rising carbon wing makes invisible downforce immediately visible.

## Visual Hook

A flush satin-carbon decklid splits open silently as twin titanium struts lift an active rear wing cleanly into laminar mist.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted satin-carbon-fiber rear decklid (`@PRODUCT_REFERENCE`) of a mid-engine supercar with flush active rear aero wing on twin titanium hydraulic struts.
- `@LOCATION_REFERENCE`: Minimalist dark matte wind-tunnel studio floor (`@LOCATION_REFERENCE`) with single laminar smoke ribbon drifting smoothly over the rear glass.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist dark matte wind-tunnel studio floor (`@LOCATION_REFERENCE`) with single laminar smoke ribbon drifting smoothly over the rear glass)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted satin-carbon-fiber rear decklid (`@PRODUCT_REFERENCE`) of a mid-engine supercar with flush active rear aero wing on twin titanium hydraulic struts)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm rear-quarter profile of `@PRODUCT_REFERENCE` lying completely flush as a thin white laminar mist stream glides over the rear engine louvers.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, twin titanium hydraulic struts elevate the satin-carbon wing smoothly upward into attack angle, deflecting the mist cleanly.

## Main Production Prompt

### A. Video Objective
Showcase active mechanical aerodynamics and carbon-weave craftsmanship.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted satin-carbon-fiber rear decklid (`@PRODUCT_REFERENCE`) of a mid-engine supercar with flush active rear aero wing on twin titanium hydraulic struts.

### D. Environment, Physical Geography & Prop Continuity
Minimalist dark matte wind-tunnel studio floor (`@LOCATION_REFERENCE`) with single laminar smoke ribbon drifting smoothly over the rear glass. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime on smooth rear-quarter arc slider, 24fps.

### F. Lighting
Overhead cool-white linear aero strip (5800K) grazing woven carbon fibers and laminar mist.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm rear-quarter profile of `@PRODUCT_REFERENCE` lying completely flush as a thin white laminar mist stream glides over the rear engine louvers.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, twin titanium hydraulic struts elevate the satin-carbon wing smoothly upward into attack angle, deflecting the mist cleanly.

### H. Audio
Subtle precision hydraulic actuator hum, clean laminar wind hiss, and quiet studio room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked wing struts, melted carbon weave, chaotic billowing smoke clouds, or extra tailpipes.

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
