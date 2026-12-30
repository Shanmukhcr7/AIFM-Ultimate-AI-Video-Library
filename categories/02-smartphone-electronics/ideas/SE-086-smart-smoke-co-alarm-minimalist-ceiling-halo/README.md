# SE-086: The Minimalist Matte-Chalk Smart Safety Sensor Halo

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home Safety
Concept ID: SE-086
Target Audience: Design-conscious homeowners and renovators aged 28–55
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Mounted flush into a clean plaster ceiling (`@LOCATION_REFERENCE`), a minimalist matte-chalk smart safety detector (`@PRODUCT_REFERENCE`) glows gently with a subtle soft warm-white pathlight halo as twilight settles.

## Creative Objective

Show architectural smart safety hardware that doubles as a calm night-pathlight.

## Why This Concept Works

Even mundane safety detectors look elevated when framed as calm architectural ceiling minimalism.

## Visual Hook

A flush ceiling sensor pulses one calm soft amber-white nightlight halo to guide a quiet hallway step without harsh glare.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-slim flush-mounted matte-chalk circular smart smoke & CO detector (`@PRODUCT_REFERENCE`) with micro-perforated radial vent ring and soft warm-white halo.
- `@LOCATION_REFERENCE`: Minimalist architectural white plaster hallway ceiling (`@LOCATION_REFERENCE`) above warm oak doorway trim at dusk.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist architectural white plaster hallway ceiling (`@LOCATION_REFERENCE`) above warm oak doorway trim at dusk)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-slim flush-mounted matte-chalk circular smart smoke & CO detector (`@PRODUCT_REFERENCE`) with micro-perforated radial vent ring and soft warm-white halo)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 35mm architectural glide looking up toward `@PRODUCT_REFERENCE` mounted flush in the clean plaster ceiling.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the subtle perimeter halo on `@PRODUCT_REFERENCE` illuminates gently in warm 2800K glow, softly washing the oak doorway.

## Main Production Prompt

### A. Video Objective
Show architectural smart safety hardware that doubles as a calm night-pathlight.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-slim flush-mounted matte-chalk circular smart smoke & CO detector (`@PRODUCT_REFERENCE`) with micro-perforated radial vent ring and soft warm-white halo.

### D. Environment, Physical Geography & Prop Continuity
Minimalist architectural white plaster hallway ceiling (`@LOCATION_REFERENCE`) above warm oak doorway trim at dusk. Fixed spatial positions throughout.

### E. Cinematography
35mm architectural upward-angled cinema lens on smooth slow dolly, 24fps.

### F. Lighting
Soft twilight hallway ambient (5800K) balanced with a gentle 2800K warm-white downward nightlight ring.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 35mm architectural glide looking up toward `@PRODUCT_REFERENCE` mounted flush in the clean plaster ceiling.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the subtle perimeter halo on `@PRODUCT_REFERENCE` illuminates gently in warm 2800K glow, softly washing the oak doorway.

### H. Audio
Quiet calm evening home stillness and subtle soft chime breath. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh blinking red alarm lights, bulky yellow plastic housing, crooked ceiling lines, or text.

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
