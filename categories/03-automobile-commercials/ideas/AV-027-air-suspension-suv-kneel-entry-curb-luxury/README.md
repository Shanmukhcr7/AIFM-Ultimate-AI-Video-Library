# AV-027: The Adaptive Air-Suspension SUV Graceful Entry Kneel

Category: Automobile and Vehicle Commercials
Subcategory: Luxury SUVs & Chassis Tech
Concept ID: AV-027
Target Audience: Executive family SUV buyers aged 32–62
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked gracefully at a travertine hotel entrance (`@LOCATION_REFERENCE`), an obsidian-black flagship SUV (`@PRODUCT_REFERENCE`) lowers its body smoothly by two inches on adaptive air suspension as warm courtesy puddle lights illuminate the step.

## Creative Objective

Visualize effortless passenger hospitality and active air-chassis engineering.

## Why This Concept Works

Watching a commanding luxury SUV visibly kneel down in courtesy light communicates effortless refinement.

## Visual Hook

Side-profile macro of a flagship SUV's wheel arch gliding smoothly downward by two inches as it parks to welcome passengers.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted obsidian-black flagship luxury SUV (`@PRODUCT_REFERENCE`) with brushed-silver lower rocker trim and 22-inch turbine alloy wheels.
- `@LOCATION_REFERENCE`: Clean travertine modern hotel driveway (`@LOCATION_REFERENCE`) bathed in warm evening architectural lighting.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean travertine modern hotel driveway (`@LOCATION_REFERENCE`) bathed in warm evening architectural lighting)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted obsidian-black flagship luxury SUV (`@PRODUCT_REFERENCE`) with brushed-silver lower rocker trim and 22-inch turbine alloy wheels)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm side-three-quarter shot of `@PRODUCT_REFERENCE` standing poised at full ride height beside the travertine curb.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the obsidian body of `@PRODUCT_REFERENCE` settles smoothly downward by two inches while subtle white sill puddle light warms the curb.

## Main Production Prompt

### A. Video Objective
Visualize effortless passenger hospitality and active air-chassis engineering.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted obsidian-black flagship luxury SUV (`@PRODUCT_REFERENCE`) with brushed-silver lower rocker trim and 22-inch turbine alloy wheels.

### D. Environment, Physical Geography & Prop Continuity
Clean travertine modern hotel driveway (`@LOCATION_REFERENCE`) bathed in warm evening architectural lighting. Fixed spatial positions throughout.

### E. Cinematography
50mm low wheel-arch-level tripod shot, 24fps, crisp body-drop reference against travertine.

### F. Lighting
Warm 3200K architectural hotel columns + crisp cool-white under-sill courtesy puddle light.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm side-three-quarter shot of `@PRODUCT_REFERENCE` standing poised at full ride height beside the travertine curb.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the obsidian body of `@PRODUCT_REFERENCE` settles smoothly downward by two inches while subtle white sill puddle light warms the curb.

### H. Audio
Whisper-quiet pneumatic air-valve exhale hiss and calm luxury hotel driveway ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbling bouncing springs, warped turbine wheels, garbled plates, or harsh strobing lights.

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
