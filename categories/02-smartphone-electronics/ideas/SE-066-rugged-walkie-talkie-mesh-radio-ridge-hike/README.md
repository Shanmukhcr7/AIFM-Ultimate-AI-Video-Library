# SE-066: The Matte-Orange Mesh Trail Communicator Ridge Check

Category: Smartphone and Electronics Advertisements
Subcategory: Outdoor & Off-Grid Tech
Concept ID: SE-066
Target Audience: Backcountry hikers, skiers, and overland groups aged 22–50
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Pausing on a high rocky mountain pass (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unclips a compact off-grid mesh communicator (`@PRODUCT_REFERENCE`) from their backpack strap and presses the side push-to-talk ridge.

## Creative Objective

Show rugged off-grid reliability when cell towers vanish.

## Why This Concept Works

High-altitude vista + tactile shoulder-strap hardware sells backcountry safety immediately.

## Visual Hook

Fingertips unclip a rugged burnt-orange off-grid communicator from a backpack strap against sweeping misty mountain valleys.

## Required References

- `@PERSON_REFERENCE`: Hiker (`@PERSON_REFERENCE`) wearing a slate technical fleece jacket and backpack shoulder strap.
- `@PRODUCT_REFERENCE`: Palm-sized rugged burnt-orange & matte-charcoal off-grid mesh communicator (`@PRODUCT_REFERENCE`) with stubby rubberized antenna and carabiner loop.
- `@LOCATION_REFERENCE`: High rocky mountain pass trailhead (`@LOCATION_REFERENCE`) overlooking vast misty green valleys below.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hiker (`@PERSON_REFERENCE`) wearing a slate technical fleece jacket and backpack shoulder strap)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — High rocky mountain pass trailhead (`@LOCATION_REFERENCE`) overlooking vast misty green valleys below)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized rugged burnt-orange & matte-charcoal off-grid mesh communicator (`@PRODUCT_REFERENCE`) with stubby rubberized antenna and carabiner loop)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium close-up 35mm shot as `@PERSON_REFERENCE` reaches up to the backpack strap and unclips `@PRODUCT_REFERENCE` cleanly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` comfortably in palm and depresses the textured side key cleanly overlooking the misty valley.

## Main Production Prompt

### A. Video Objective
Show rugged off-grid reliability when cell towers vanish.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Hiker (`@PERSON_REFERENCE`) wearing a slate technical fleece jacket and backpack shoulder strap interacting naturally with Palm-sized rugged burnt-orange & matte-charcoal off-grid mesh communicator (`@PRODUCT_REFERENCE`) with stubby rubberized antenna and carabiner loop.

### D. Environment, Physical Geography & Prop Continuity
High rocky mountain pass trailhead (`@LOCATION_REFERENCE`) overlooking vast misty green valleys below. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens at 24fps, crisp medium close-up with sweeping valley depth.

### F. Lighting
Crisp high-altitude overcast daylight (5800K) making burnt-orange polymer pop against slate and granite.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium close-up 35mm shot as `@PERSON_REFERENCE` reaches up to the backpack strap and unclips `@PRODUCT_REFERENCE` cleanly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` comfortably in palm and depresses the textured side key cleanly overlooking the misty valley.

### H. Audio
Crisp carabiner gate snap, solid rubberized button click, and sweeping high-mountain wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid extra antennas, garbled tiny monochrome screen text, deformed hands, or floating carabiner.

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
