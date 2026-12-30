# AV-050: The Chrome Wing-Mirror Sunset Horizon Reflection

Category: Automobile and Vehicle Commercials
Subcategory: Cinematic Automotive Storytelling
Concept ID: AV-050
Target Audience: Classic car lovers, filmmakers, and road-trip dreamers aged 22–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising effortlessly down an open desert highway at sunset (`@LOCATION_REFERENCE`), a polished chrome bullet mirror (`@PRODUCT_REFERENCE`) on a deep navy classic door flank holds a crisp glowing reflection of the empty golden road receding behind.

## Creative Objective

Distill pure open-road freedom into a single poetic automotive framing shot.

## Why This Concept Works

Mirror-reflection highway shots are iconic cinema shorthand for leaving everything behind.

## Visual Hook

Tight macro on a polished chrome wing-mirror reflecting a glowing amber desert highway receding behind an open-top grand tourer.

## Required References

- `@PRODUCT_REFERENCE`: Polished chrome bullet wing-mirror (`@PRODUCT_REFERENCE`) mounted on the deep navy-blue door flank of a classic open-top grand tourer.
- `@LOCATION_REFERENCE`: Open two-lane desert highway at fiery amber-gold sunset (`@LOCATION_REFERENCE`) with warm blurred asphalt receding behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Open two-lane desert highway at fiery amber-gold sunset (`@LOCATION_REFERENCE`) with warm blurred asphalt receding behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Polished chrome bullet wing-mirror (`@PRODUCT_REFERENCE`) mounted on the deep navy-blue door flank of a classic open-top grand tourer)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up locking onto `@PRODUCT_REFERENCE` as warm golden desert asphalt glides smoothly behind in the background bokeh.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera shift brings the glowing amber sunset horizon inside the chrome mirror glass into razor focus.

## Main Production Prompt

### A. Video Objective
Distill pure open-road freedom into a single poetic automotive framing shot.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Polished chrome bullet wing-mirror (`@PRODUCT_REFERENCE`) mounted on the deep navy-blue door flank of a classic open-top grand tourer.

### D. Environment, Physical Geography & Prop Continuity
Open two-lane desert highway at fiery amber-gold sunset (`@LOCATION_REFERENCE`) with warm blurred asphalt receding behind. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime mounted steadily outside the driver door, 24fps, shallow background motion blur.

### F. Lighting
Rich 3600K fiery amber-gold sunset light wrapping around polished chrome and deep navy paint.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up locking onto `@PRODUCT_REFERENCE` as warm golden desert asphalt glides smoothly behind in the background bokeh.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera shift brings the glowing amber sunset horizon inside the chrome mirror glass into razor focus.

### H. Audio
Warm classic V8 highway cruise purr and gentle open-top desert wind rush. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid distorted warped mirror reflections, modern digital blind-spot icons, shaky camera rattle, or garbled road signs.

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
