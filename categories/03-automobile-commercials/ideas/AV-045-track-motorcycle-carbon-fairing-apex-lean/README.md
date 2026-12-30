# AV-045: The Matte-Carbon Superbike Apex Kerb Lean Macro

Category: Automobile and Vehicle Commercials
Subcategory: Sport Motorcycles & Track
Concept ID: AV-045
Target Audience: Sportbike riders and MotoGP/track-day fans aged 18–45
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Carving smoothly through a sunlit racetrack apex (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` leans a raw matte-carbon superbike (`@PRODUCT_REFERENCE`) cleanly toward the red-and-white curb with rock-steady chassis poise.

## Creative Objective

Capture pure cornering geometry, rider body-position symmetry, and carbon-fiber track craft.

## Why This Concept Works

Low kerbside apex tracking shots convey speed and lean precision without chaotic editing.

## Visual Hook

Low kerbside macro as a matte-carbon superbike leans cleanly to 50 degrees past red-and-white apex curbing.

## Required References

- `@PERSON_REFERENCE`: Track rider (`@PERSON_REFERENCE`) wearing matte-black perforated leather racing suit, knee sliders, and dark-visored aero helmet.
- `@PRODUCT_REFERENCE`: Sculpted raw matte-carbon-fiber track superbike (`@PRODUCT_REFERENCE`) with forged aluminum swingarm and titanium MotoGP-style underbelly exhaust.
- `@LOCATION_REFERENCE`: Sunlit asphalt racetrack apex corner (`@LOCATION_REFERENCE`) with crisp red-and-white painted curbing.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Track rider (`@PERSON_REFERENCE`) wearing matte-black perforated leather racing suit, knee sliders, and dark-visored aero helmet)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit asphalt racetrack apex corner (`@LOCATION_REFERENCE`) with crisp red-and-white painted curbing)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted raw matte-carbon-fiber track superbike (`@PRODUCT_REFERENCE`) with forged aluminum swingarm and titanium MotoGP-style underbelly exhaust)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 85mm kerbside shot as `@PERSON_REFERENCE` and `@PRODUCT_REFERENCE` tip smoothly inward toward the red-and-white apex curbing.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds a razor-clean 50-degree lean angle past camera before rolling smoothly upright onto the exit.

## Main Production Prompt

### A. Video Objective
Capture pure cornering geometry, rider body-position symmetry, and carbon-fiber track craft.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Track rider (`@PERSON_REFERENCE`) wearing matte-black perforated leather racing suit, knee sliders, and dark-visored aero helmet interacting naturally with Sculpted raw matte-carbon-fiber track superbike (`@PRODUCT_REFERENCE`) with forged aluminum swingarm and titanium MotoGP-style underbelly exhaust.

### D. Environment, Physical Geography & Prop Continuity
Sunlit asphalt racetrack apex corner (`@LOCATION_REFERENCE`) with crisp red-and-white painted curbing. Fixed spatial positions throughout.

### E. Cinematography
85mm low kerbside pan tracking the rider's knee slider and carbon fairing through apex, 24fps.

### F. Lighting
Warm crisp afternoon track sun (4600K) catching raw matte-carbon weave and painted red-white curbing.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 85mm kerbside shot as `@PERSON_REFERENCE` and `@PRODUCT_REFERENCE` tip smoothly inward toward the red-and-white apex curbing.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds a razor-clean 50-degree lean angle past camera before rolling smoothly upright onto the exit.

### H. Audio
Crisp high-revving titanium exhaust sweep Doppler pass and clean wind rush. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crashing bike, extra wheels, warped spoke rims, garbled race numbers, or distorted rider limbs.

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
