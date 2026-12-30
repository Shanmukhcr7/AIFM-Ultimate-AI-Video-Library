# AV-044: The Timber Solar-Carport Home EV Morning Unplug

Category: Automobile and Vehicle Commercials
Subcategory: EV Lifestyle & Home Charging
Concept ID: AV-044
Target Audience: Suburban homeowners and solar-EV adopters aged 28–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Beneath a sunlit cedar solar carport (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unplugs the home wall charger from a matte-silver electric crossover (`@PRODUCT_REFERENCE`), hangs the coiled cord neatly on its dock, and opens the driver door.

## Creative Objective

Make waking up to a full electric charge feel effortless and sunlit.

## Why This Concept Works

Showing the simple 3-second morning unplug-and-go routine demystifies home EV ownership completely.

## Visual Hook

Fingertips unplug a sleek matte-black home charger at 8:00 AM beneath a sunlit timber solar carport—ready for the day with zero gas-station stops.

## Required References

- `@PERSON_REFERENCE`: Homeowner (`@PERSON_REFERENCE`) wearing a tailored olive commuter jacket holding a stainless travel mug.
- `@PRODUCT_REFERENCE`: Clean matte-silver family electric crossover (`@PRODUCT_REFERENCE`) parked beneath a modern cedar-and-steel home solar carport with sleek wall-mounted charger.
- `@LOCATION_REFERENCE`: Sunlit modern architectural home driveway at crisp morning (`@LOCATION_REFERENCE`) lined with ornamental grasses.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Homeowner (`@PERSON_REFERENCE`) wearing a tailored olive commuter jacket holding a stainless travel mug)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern architectural home driveway at crisp morning (`@LOCATION_REFERENCE`) lined with ornamental grasses)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean matte-silver family electric crossover (`@PRODUCT_REFERENCE`) parked beneath a modern cedar-and-steel home solar carport with sleek wall-mounted charger)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium close-up 50mm shot as `@PERSON_REFERENCE` presses the release button on the home charger handle and pulls it cleanly from `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` hangs the connector neatly onto the wall dock as the flush charge door glides shut cleanly.

## Main Production Prompt

### A. Video Objective
Make waking up to a full electric charge feel effortless and sunlit.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Homeowner (`@PERSON_REFERENCE`) wearing a tailored olive commuter jacket holding a stainless travel mug interacting naturally with Clean matte-silver family electric crossover (`@PRODUCT_REFERENCE`) parked beneath a modern cedar-and-steel home solar carport with sleek wall-mounted charger.

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern architectural home driveway at crisp morning (`@LOCATION_REFERENCE`) lined with ornamental grasses. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at carport pillar height, 24fps, smooth slight dolly follow.

### F. Lighting
Bright crisp morning sunlight (5000K) filtering cleanly beside cedar carport beams.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium close-up 50mm shot as `@PERSON_REFERENCE` presses the release button on the home charger handle and pulls it cleanly from `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` hangs the connector neatly onto the wall dock as the flush charge door glides shut cleanly.

### H. Audio
Crisp charger latch release click, soft coiled cable tap on wall dock, and cheerful morning neighborhood birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid tangled messy cables, garbled wall-charger screen numbers, extra charge ports, or distorted hands.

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
