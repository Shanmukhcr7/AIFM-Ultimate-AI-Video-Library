# AV-068: The Matte-Silver Electric Commuter Moto Bridge Sunrise

Category: Automobile and Vehicle Commercials
Subcategory: Urban Electric Motorcycles
Concept ID: AV-068
Target Audience: Tech commuters and modern motorcycle buyers aged 24–48
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Crossing a grand suspension bridge at golden sunrise (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` leans a matte-silver electric streetfighter (`@PRODUCT_REFERENCE`) smoothly along the sweeping deck through warm cable shadow rhythms.

## Creative Objective

Showcase exhilarating silent electric commuting framed against iconic bridge architecture.

## Why This Concept Works

Rhythmic bridge-cable sun shadows flashing smoothly across matte silver paint deliver effortless motion energy.

## Visual Hook

Golden sunrise shafts slice between suspension bridge cables as a sculpted electric streetfighter glides silently past morning mist.

## Required References

- `@PERSON_REFERENCE`: Rider (`@PERSON_REFERENCE`) wearing a sleek matte-grey modular helmet, tailored technical commuter jacket, and black leather gloves.
- `@PRODUCT_REFERENCE`: Sculpted matte-silver & carbon urban electric streetfighter motorcycle (`@PRODUCT_REFERENCE`) with sleek horizontal LED blade headlamp and belt drive.
- `@LOCATION_REFERENCE`: Sweeping suspension bridge deck at golden sunrise (`@LOCATION_REFERENCE`) with warm steel cables and misty harbor water below.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Rider (`@PERSON_REFERENCE`) wearing a sleek matte-grey modular helmet, tailored technical commuter jacket, and black leather gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sweeping suspension bridge deck at golden sunrise (`@LOCATION_REFERENCE`) with warm steel cables and misty harbor water below)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted matte-silver & carbon urban electric streetfighter motorcycle (`@PRODUCT_REFERENCE`) with sleek horizontal LED blade headlamp and belt drive)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low 50mm side-tracking shot cruising alongside `@PERSON_REFERENCE` and `@PRODUCT_REFERENCE` as warm bridge cable shadows sweep rhythmically over the matte-silver tank.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera arcs gently ahead of the sleek horizontal LED headlamp cutting smoothly toward the sunlit bridge tower.

## Main Production Prompt

### A. Video Objective
Showcase exhilarating silent electric commuting framed against iconic bridge architecture.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Rider (`@PERSON_REFERENCE`) wearing a sleek matte-grey modular helmet, tailored technical commuter jacket, and black leather gloves interacting naturally with Sculpted matte-silver & carbon urban electric streetfighter motorcycle (`@PRODUCT_REFERENCE`) with sleek horizontal LED blade headlamp and belt drive.

### D. Environment, Physical Geography & Prop Continuity
Sweeping suspension bridge deck at golden sunrise (`@LOCATION_REFERENCE`) with warm steel cables and misty harbor water below. Fixed spatial positions throughout.

### E. Cinematography
50mm low chase-vehicle tracking shot gliding smoothly beside the front fork, 24fps.

### F. Lighting
Warm 3900K golden sunrise beams slicing cleanly through suspension cables against cool misty harbor air.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low 50mm side-tracking shot cruising alongside `@PERSON_REFERENCE` and `@PRODUCT_REFERENCE` as warm bridge cable shadows sweep rhythmically over the matte-silver tank.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera arcs gently ahead of the sleek horizontal LED headlamp cutting smoothly toward the sunlit bridge tower.

### H. Audio
Clean aerodynamic helmet wind rush, subtle high-tech electric belt drive whine, and gentle distant harbor horn. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid exhaust pipes appearing, warped spoke rims, flickering strobing sunlight, or distorted rider.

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
- **Duration:** 15 seconds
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
