# AV-064: The Low-Floor Electric Transit Van Flush Ramp Deploy

Category: Automobile and Vehicle Commercials
Subcategory: Accessible Mobility & Transit
Concept ID: AV-064
Target Audience: Families, municipal transit planners, and accessibility buyers aged 28–60
Recommended Platform: LinkedIn Video / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Stopped cleanly beside a sunlit architectural curb (`@LOCATION_REFERENCE`), a low-floor matte-silver electric transit van (`@PRODUCT_REFERENCE`) opens its wide sliding door and glides a motorized non-slip aluminum ramp smoothly down onto the sidewalk.

## Creative Objective

Showcase dignified, effortless universal accessibility engineering.

## Why This Concept Works

Smooth silent low-angle ramp deployment demonstrates thoughtful engineering clearly and respectfully.

## Visual Hook

At curb height, a hidden anodized aluminum boarding ramp glides silently out from beneath a low-floor electric van to meet the sidewalk flush.

## Required References

- `@PRODUCT_REFERENCE`: Clean modern matte-silver low-floor electric accessibility van (`@PRODUCT_REFERENCE`) with motorized under-floor aluminum boarding ramp and non-slip slate surface.
- `@LOCATION_REFERENCE`: Sunlit modern architectural hospital/transit drop-off sidewalk curb (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern architectural hospital/transit drop-off sidewalk curb (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean modern matte-silver low-floor electric accessibility van (`@PRODUCT_REFERENCE`) with motorized under-floor aluminum boarding ramp and non-slip slate surface)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm curb shot as the wide side door of `@PRODUCT_REFERENCE` opens and the concealed aluminum ramp slides horizontally outward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the ramp angles smoothly downward until its tapered edge rests flush on the concrete sidewalk.

## Main Production Prompt

### A. Video Objective
Showcase dignified, effortless universal accessibility engineering.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Clean modern matte-silver low-floor electric accessibility van (`@PRODUCT_REFERENCE`) with motorized under-floor aluminum boarding ramp and non-slip slate surface.

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern architectural hospital/transit drop-off sidewalk curb (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm curb-level slider tracking the ramp lip touching the concrete sidewalk, 24fps.

### F. Lighting
Bright clean morning architectural daylight (5200K) catching non-slip aluminum tread.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm curb shot as the wide side door of `@PRODUCT_REFERENCE` opens and the concealed aluminum ramp slides horizontally outward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the ramp angles smoothly downward until its tapered edge rests flush on the concrete sidewalk.

### H. Audio
Whisper-quiet electric servo motor glide, soft rubber-edge sidewalk contact tap, and gentle morning city ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid steep jerky ramp drop, crooked door frame, garbled transit decals, or floating ramp.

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
