# AV-090: The Anodized Red Billet Track Tow-Hook Thread-In

Category: Automobile and Vehicle Commercials
Subcategory: Track Prep & Motorsport Hardware
Concept ID: AV-090
Target Audience: Track-day drivers and weekend autocross builders aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

During crisp morning paddock prep (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pops open the front bumper cover of a matte-white coupe and threads an anodized crimson billet tow hook (`@PRODUCT_REFERENCE`) smoothly home.

## Creative Objective

Celebrate authentic weekend track-day preparation ritual.

## Why This Concept Works

Every track-day driver recognizes threading in the front tow hook at 7:00 AM as the official start of track day.

## Visual Hook

Gloved hand pops a tiny square bumper cover open and threads in a CNC-machined crimson billet tow hook—signaling track day has begun.

## Required References

- `@PERSON_REFERENCE`: Driver's hands (`@PERSON_REFERENCE`) wearing a clean black mechanic glove.
- `@PRODUCT_REFERENCE`: CNC-machined anodized crimson billet folding track tow hook (`@PRODUCT_REFERENCE`) threading cleanly into the front bumper receiver of a matte-white track coupe.
- `@LOCATION_REFERENCE`: Sunlit morning racetrack paddock concrete pad (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver's hands (`@PERSON_REFERENCE`) wearing a clean black mechanic glove)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit morning racetrack paddock concrete pad (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (CNC-machined anodized crimson billet folding track tow hook (`@PRODUCT_REFERENCE`) threading cleanly into the front bumper receiver of a matte-white track coupe)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns the threaded steel shaft of `@PRODUCT_REFERENCE` into the recessed front bumper socket.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` spins `@PRODUCT_REFERENCE` smoothly clockwise until it locks upright and folds the ring flush.

## Main Production Prompt

### A. Video Objective
Celebrate authentic weekend track-day preparation ritual.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver's hands (`@PERSON_REFERENCE`) wearing a clean black mechanic glove interacting naturally with CNC-machined anodized crimson billet folding track tow hook (`@PRODUCT_REFERENCE`) threading cleanly into the front bumper receiver of a matte-white track coupe.

### D. Environment, Physical Geography & Prop Continuity
Sunlit morning racetrack paddock concrete pad (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bumper height, 24fps, crisp billet thread focus.

### F. Lighting
Fresh morning paddock sunlight (5000K) catching crimson anodized aluminum and matte-white bumper.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns the threaded steel shaft of `@PRODUCT_REFERENCE` into the recessed front bumper socket.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` spins `@PRODUCT_REFERENCE` smoothly clockwise until it locks upright and folds the ring flush.

### H. Audio
Crisp machined steel thread spin, solid metal collar stop click, and quiet morning racetrack paddock ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked cross-threaded hook, melting bumper paint, garbled track decals, or distorted gloves.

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
