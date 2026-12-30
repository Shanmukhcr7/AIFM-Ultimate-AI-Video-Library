# AV-037: The Anodized Pickup Bed Cleat Slide & Lock

Category: Automobile and Vehicle Commercials
Subcategory: Trucks & Utility Hardware
Concept ID: AV-037
Target Audience: Weekend riders, contractors, and compact-truck owners aged 24–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside an open pickup bed (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides a forged quick-lock cleat (`@PRODUCT_REFERENCE`) smoothly along the anodized bed rail to align with a cargo strap and locks it down tight.

## Creative Objective

Show smart modular bed utility that adapts to any cargo geometry in seconds.

## Why This Concept Works

Fixed tie-down hooks are always in the wrong spot; sliding rail cleats solve real hauling frustration.

## Visual Hook

Gloved hand slides a forged tie-down cleat smoothly along an aluminum bed rail and twists one knurled knob rock-solid.

## Required References

- `@PERSON_REFERENCE`: Owner's gloved hand (`@PERSON_REFERENCE`) wearing a dark olive work-shirt cuff.
- `@PRODUCT_REFERENCE`: Machined satin-black aluminum truck-bed T-slot cargo rail (`@PRODUCT_REFERENCE`) with knurled quick-lock forged tie-down cleat.
- `@LOCATION_REFERENCE`: Sunlit dark spray-lined compact pickup truck bed (`@LOCATION_REFERENCE`) with dirt-bike front tire resting cleanly against the bulkhead.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Owner's gloved hand (`@PERSON_REFERENCE`) wearing a dark olive work-shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit dark spray-lined compact pickup truck bed (`@LOCATION_REFERENCE`) with dirt-bike front tire resting cleanly against the bulkhead)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Machined satin-black aluminum truck-bed T-slot cargo rail (`@PRODUCT_REFERENCE`) with knurled quick-lock forged tie-down cleat)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` loosens the knurled knob on `@PRODUCT_REFERENCE` and glides the cleat smoothly along the T-slot rail.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` twists the knurled locking collar tight and tugs the cleat cleanly to verify zero play.

## Main Production Prompt

### A. Video Objective
Show smart modular bed utility that adapts to any cargo geometry in seconds.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Owner's gloved hand (`@PERSON_REFERENCE`) wearing a dark olive work-shirt cuff interacting naturally with Machined satin-black aluminum truck-bed T-slot cargo rail (`@PRODUCT_REFERENCE`) with knurled quick-lock forged tie-down cleat.

### D. Environment, Physical Geography & Prop Continuity
Sunlit dark spray-lined compact pickup truck bed (`@LOCATION_REFERENCE`) with dirt-bike front tire resting cleanly against the bulkhead. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at bed-rail height, 24fps, crisp mechanical lock focus.

### F. Lighting
Warm crisp morning sunlight (4900K) grazing anodized black aluminum rail and textured spray-in bedliner.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` loosens the knurled knob on `@PRODUCT_REFERENCE` and glides the cleat smoothly along the T-slot rail.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` twists the knurled locking collar tight and tugs the cleat cleanly to verify zero play.

### H. Audio
Crisp aluminum rail slide whisper, solid metal collar lock, and quiet morning driveway ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbly loose cleat, crooked rail tracks, extra motorcycle wheels, or distorted gloves.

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
