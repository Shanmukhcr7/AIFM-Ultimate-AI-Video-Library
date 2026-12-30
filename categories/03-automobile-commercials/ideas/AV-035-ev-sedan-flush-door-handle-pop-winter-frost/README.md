# AV-035: The Heated Flush EV Door Handle Morning Frost Break

Category: Automobile and Vehicle Commercials
Subcategory: EV Engineering & Winter Tech
Concept ID: AV-035
Target Audience: Cold-climate EV buyers and automotive engineering fans aged 26–55
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked in a crisp winter sunrise driveway (`@LOCATION_REFERENCE`), a frosted matte-silver EV door (`@PRODUCT_REFERENCE`) activates its motorized ice-breaker handle, pushing cleanly outward through delicate morning frost.

## Creative Objective

Reassure cold-weather EV buyers that flush aerodynamic handles work reliably in winter frost.

## Why This Concept Works

Every winter driver worries about frozen flush door handles; showing crisp frost-break torque solves that fear visually.

## Visual Hook

Morning frost crystals shimmer along a seamless silver door—then a motorized flush handle cracks through the thin ice glaze smoothly.

## Required References

- `@PRODUCT_REFERENCE`: Matte-silver electric sedan door panel (`@PRODUCT_REFERENCE`) with motorized flush-retractable anodized handle coated in delicate morning frost crystals.
- `@LOCATION_REFERENCE`: Crisp snow-dusted residential driveway at blue-gold winter sunrise (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp snow-dusted residential driveway at blue-gold winter sunrise (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-silver electric sedan door panel (`@PRODUCT_REFERENCE`) with motorized flush-retractable anodized handle coated in delicate morning frost crystals)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Extreme 85mm macro of the frosted flush handle seam on `@PRODUCT_REFERENCE` catching crisp winter sunrise light.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the motorized handle drives cleanly outward, cracking the thin frost seal cleanly as tiny ice flakes fall.

## Main Production Prompt

### A. Video Objective
Reassure cold-weather EV buyers that flush aerodynamic handles work reliably in winter frost.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Matte-silver electric sedan door panel (`@PRODUCT_REFERENCE`) with motorized flush-retractable anodized handle coated in delicate morning frost crystals.

### D. Environment, Physical Geography & Prop Continuity
Crisp snow-dusted residential driveway at blue-gold winter sunrise (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at door-handle height, 24fps, crisp ice crystal focus.

### F. Lighting
Warm low winter sunrise glint (4200K) sparkling across frost crystals and cool blue sky shadow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Extreme 85mm macro of the frosted flush handle seam on `@PRODUCT_REFERENCE` catching crisp winter sunrise light.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the motorized handle drives cleanly outward, cracking the thin frost seal cleanly as tiny ice flakes fall.

### H. Audio
Crisp thin ice crackle, solid motorized handle actuator hum, and quiet winter morning stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant snowstorms, crooked handle geometry, melting plastic door, or garbled door badges.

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
