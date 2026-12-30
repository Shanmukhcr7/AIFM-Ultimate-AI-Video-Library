# AV-028: The Flat-Fold Rear Cabin Gravel Bike Weekend Load

Category: Automobile and Vehicle Commercials
Subcategory: Practicality & Lifestyle Vehicles
Concept ID: AV-028
Target Audience: Active urban cyclists, weekend travelers, and hatchback buyers aged 22–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sunlit Saturday morning courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` stands behind an open sportback hatchback (`@PRODUCT_REFERENCE`) and slides a matte-sage gravel bicycle smoothly onto the flat-folded cargo floor.

## Creative Objective

Prove big-adventure cargo practicality inside a sleek compact city footprint.

## Why This Concept Works

Every urban cyclist wants to fit a bike inside a compact car; seeing it slide in cleanly beats any liter-volume spec.

## Visual Hook

Power liftgate glides open onto a surprisingly spacious flat-folded cargo bay—sliding a full gravel bike cleanly inside with zero roof rack.

## Required References

- `@PERSON_REFERENCE`: Cyclist (`@PERSON_REFERENCE`) wearing a clean olive athletic pullover and tailored shorts.
- `@PRODUCT_REFERENCE`: Sleek pearl-white compact sportback hatchback (`@PRODUCT_REFERENCE`) with open power liftgate and completely flat-folded rear cargo bay.
- `@LOCATION_REFERENCE`: Sunlit city apartment courtyard driveway (`@LOCATION_REFERENCE`) on a crisp Saturday morning.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Cyclist (`@PERSON_REFERENCE`) wearing a clean olive athletic pullover and tailored shorts)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit city apartment courtyard driveway (`@LOCATION_REFERENCE`) on a crisp Saturday morning)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek pearl-white compact sportback hatchback (`@PRODUCT_REFERENCE`) with open power liftgate and completely flat-folded rear cargo bay)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium 35mm rear shot as `@PERSON_REFERENCE` lifts the lightweight gravel bike smoothly toward the wide open cargo opening of `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the bike cleanly onto the flat cargo floor and steps back with easy clearance.

## Main Production Prompt

### A. Video Objective
Prove big-adventure cargo practicality inside a sleek compact city footprint.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Cyclist (`@PERSON_REFERENCE`) wearing a clean olive athletic pullover and tailored shorts interacting naturally with Sleek pearl-white compact sportback hatchback (`@PRODUCT_REFERENCE`) with open power liftgate and completely flat-folded rear cargo bay.

### D. Environment, Physical Geography & Prop Continuity
Sunlit city apartment courtyard driveway (`@LOCATION_REFERENCE`) on a crisp Saturday morning. Fixed spatial positions throughout.

### E. Cinematography
35mm rear three-quarter cinema lens on gentle slider, 24fps.

### F. Lighting
Bright crisp morning courtyard sunlight (5000K) illuminating the clean dark cargo liner.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium 35mm rear shot as `@PERSON_REFERENCE` lifts the lightweight gravel bike smoothly toward the wide open cargo opening of `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the bike cleanly onto the flat cargo floor and steps back with easy clearance.

### H. Audio
Soft rubber tire brush on cargo carpet, crisp lightweight frame settle, and cheerful morning courtyard birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bent bike frame, extra bicycle wheels, crooked liftgate, or distorted hands.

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
