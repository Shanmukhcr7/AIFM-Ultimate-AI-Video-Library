# SE-054: The Cantilevered Aluminum Smart Desk Light Dusk Sweep

Category: Smartphone and Electronics Advertisements
Subcategory: Desk Peripherals & Lighting
Concept ID: SE-054
Target Audience: Architects, designers, and late-night creatives aged 24–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a twilight architect desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides one finger along the top capacitive bar of a cantilevered aluminum lamp (`@PRODUCT_REFERENCE`), warming the desk light smoothly into golden amber.

## Creative Objective

Show frictionless capacitive dimming and precision counterweight engineering.

## Why This Concept Works

Watching real color-temperature warmth sweep across a walnut desk in one finger slide is instantly satisfying.

## Visual Hook

One fingertip glides along a capacitive aluminum light bar—sweeping color temperature seamlessly from crisp daylight to cozy evening amber.

## Required References

- `@PERSON_REFERENCE`: Designer's hand (`@PERSON_REFERENCE`) wearing a clean slate-grey merino cuff.
- `@PRODUCT_REFERENCE`: Minimalist cantilevered brushed-aluminum smart desk task lamp (`@PRODUCT_REFERENCE`) with precision counterweight pivot and warm-to-cool linear diffuser.
- `@LOCATION_REFERENCE`: Dark smoked-walnut architect desk at twilight (`@LOCATION_REFERENCE`) with sketchpad and brass ruler resting cleanly below.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Designer's hand (`@PERSON_REFERENCE`) wearing a clean slate-grey merino cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark smoked-walnut architect desk at twilight (`@LOCATION_REFERENCE`) with sketchpad and brass ruler resting cleanly below)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist cantilevered brushed-aluminum smart desk task lamp (`@PRODUCT_REFERENCE`) with precision counterweight pivot and warm-to-cool linear diffuser)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium close-up of `@PRODUCT_REFERENCE` poised cleanly over the twilight desk as `@PERSON_REFERENCE` touches the top aluminum light bar.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides their finger smoothly rightward, shifting the lamp output cleanly to warm 3000K amber across the sketchpad.

## Main Production Prompt

### A. Video Objective
Show frictionless capacitive dimming and precision counterweight engineering.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Designer's hand (`@PERSON_REFERENCE`) wearing a clean slate-grey merino cuff interacting naturally with Minimalist cantilevered brushed-aluminum smart desk task lamp (`@PRODUCT_REFERENCE`) with precision counterweight pivot and warm-to-cool linear diffuser.

### D. Environment, Physical Geography & Prop Continuity
Dark smoked-walnut architect desk at twilight (`@LOCATION_REFERENCE`) with sketchpad and brass ruler resting cleanly below. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema prime on smooth tripod slider, 24fps, crisp desk framing.

### F. Lighting
Cool blue twilight window ambient transitioning cleanly as `@PRODUCT_REFERENCE` casts warm 3000K task light across walnut and paper.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium close-up of `@PRODUCT_REFERENCE` poised cleanly over the twilight desk as `@PERSON_REFERENCE` touches the top aluminum light bar.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides their finger smoothly rightward, shifting the lamp output cleanly to warm 3000K amber across the sketchpad.

### H. Audio
Subtle capacitive touch stillness, gentle sleeve movement, and quiet twilight studio tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flickering LED bars, wobbling lamp arm, garbled touch icons, or extra fingers.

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
