# SE-036: The Pocket Smartphone Thermal Attachment Copper-Pipe Check

Category: Smartphone and Electronics Advertisements
Subcategory: Pro Diagnostics & Mobile Tools
Concept ID: SE-036
Target Audience: Engineers, HVAC technicians, and hardware makers aged 24–55
Recommended Platform: YouTube Shorts / LinkedIn Video (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a clean mechanical utility room (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` plugs a pocket thermal camera attachment (`@PRODUCT_REFERENCE`) into the base of a smartphone and aims the germanium lens toward brushed copper manifold pipes.

## Creative Objective

Show instant pro-grade diagnostic capability built onto any pocket smartphone.

## Why This Concept Works

Turning an everyday phone into a precision inspection tool in one plug-in click creates immediate utility value.

## Visual Hook

Fingertips snap a compact germanium-lens thermal module cleanly into the bottom USB-C port of a rugged smartphone.

## Required References

- `@PERSON_REFERENCE`: Building engineer's hands (`@PERSON_REFERENCE`) wearing dark navy workwear sleeves.
- `@PRODUCT_REFERENCE`: Pocket-sized rugged matte-black smartphone thermal camera module (`@PRODUCT_REFERENCE`) with recessed germanium infrared lens.
- `@LOCATION_REFERENCE`: Clean industrial mechanical room (`@LOCATION_REFERENCE`) with brushed copper pipes and pressure valves in crisp work-light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Building engineer's hands (`@PERSON_REFERENCE`) wearing dark navy workwear sleeves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean industrial mechanical room (`@LOCATION_REFERENCE`) with brushed copper pipes and pressure valves in crisp work-light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pocket-sized rugged matte-black smartphone thermal camera module (`@PRODUCT_REFERENCE`) with recessed germanium infrared lens)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` aligns and seats `@PRODUCT_REFERENCE` cleanly into the bottom port of the dark-screened smartphone.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts the assembly smoothly toward the brushed copper pipes, keeping the iridescent germanium optic sharp.

## Main Production Prompt

### A. Video Objective
Show instant pro-grade diagnostic capability built onto any pocket smartphone.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Building engineer's hands (`@PERSON_REFERENCE`) wearing dark navy workwear sleeves interacting naturally with Pocket-sized rugged matte-black smartphone thermal camera module (`@PRODUCT_REFERENCE`) with recessed germanium infrared lens.

### D. Environment, Physical Geography & Prop Continuity
Clean industrial mechanical room (`@LOCATION_REFERENCE`) with brushed copper pipes and pressure valves in crisp work-light. Fixed spatial positions throughout.

### E. Cinematography
50mm handheld-stabilized cinema lens at 24fps, crisp mechanical close-up.

### F. Lighting
Cool industrial LED work light (5600K) catching warm copper pipe highlights and iridescent germanium lens sheen.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` aligns and seats `@PRODUCT_REFERENCE` cleanly into the bottom port of the dark-screened smartphone.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts the assembly smoothly toward the brushed copper pipes, keeping the iridescent germanium optic sharp.

### H. Audio
Clean USB-C lock click, subtle utility room hum, and crisp sleeve fabric motion. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled fake thermal screen UI overlays, extra lenses, warped copper pipes, or distorted hands.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
