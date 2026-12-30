# AV-081: The Integrated Tailgate Step & Grab-Handle Unfold

Category: Automobile and Vehicle Commercials
Subcategory: Truck Utility & Ergonomics
Concept ID: AV-081
Target Audience: Pickup truck buyers, contractors, and outdoor haulers aged 26–60
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing behind an open pickup tailgate (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flips out the concealed aluminum center step (`@PRODUCT_REFERENCE`), pulls up the integrated assist handle, and steps effortlessly up into the bed.

## Creative Objective

Show smart integrated tailgate ergonomics that save knees and backs daily.

## Why This Concept Works

Practical built-in truck steps sell immediately to real owners who climb into beds every week.

## Visual Hook

Fingertips pull a recessed aluminum step cleanly out of a lowered tailgate—turning a high truck bed into effortless two-step entry.

## Required References

- `@PERSON_REFERENCE`: Builder (`@PERSON_REFERENCE`) wearing sturdy leather work boots and dark denim work pants.
- `@PRODUCT_REFERENCE`: Matte-charcoal pickup truck lowered tailgate (`@PRODUCT_REFERENCE`) with recessed flip-down aluminum center step and pop-up yellow-accented assist handle.
- `@LOCATION_REFERENCE`: Sunlit clean residential timber-deck workshop driveway (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Builder (`@PERSON_REFERENCE`) wearing sturdy leather work boots and dark denim work pants)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit clean residential timber-deck workshop driveway (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-charcoal pickup truck lowered tailgate (`@PRODUCT_REFERENCE`) with recessed flip-down aluminum center step and pop-up yellow-accented assist handle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 35mm shot as `@PERSON_REFERENCE` flips down the concealed aluminum step from the end face of `@PRODUCT_REFERENCE` until it locks solid.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` steps firmly onto the sturdy aluminum tread with one work boot and climbs smoothly into the truck bed.

## Main Production Prompt

### A. Video Objective
Show smart integrated tailgate ergonomics that save knees and backs daily.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Builder (`@PERSON_REFERENCE`) wearing sturdy leather work boots and dark denim work pants interacting naturally with Matte-charcoal pickup truck lowered tailgate (`@PRODUCT_REFERENCE`) with recessed flip-down aluminum center step and pop-up yellow-accented assist handle.

### D. Environment, Physical Geography & Prop Continuity
Sunlit clean residential timber-deck workshop driveway (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
35mm rear-quarter cinema lens at knee height, 24fps.

### F. Lighting
Bright crisp morning driveway sunlight (5000K) catching non-slip aluminum step tread.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 35mm shot as `@PERSON_REFERENCE` flips down the concealed aluminum step from the end face of `@PRODUCT_REFERENCE` until it locks solid.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` steps firmly onto the sturdy aluminum tread with one work boot and climbs smoothly into the truck bed.

### H. Audio
Crisp aluminum hinge lock clank, solid work-boot step thud on metal tread, and quiet morning driveway ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bending flimsy step, missing tailgate hinges, garbled tailgate letters, or distorted boots.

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
