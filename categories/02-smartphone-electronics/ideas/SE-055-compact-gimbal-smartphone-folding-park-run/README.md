# SE-055: The Pocket Folding Smartphone Gimbal One-Snap Balance

Category: Smartphone and Electronics Advertisements
Subcategory: Mobile Filmmaking Gear
Concept ID: SE-055
Target Audience: Travel vloggers, parents, and Reels creators aged 18–40
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit botanical park path (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unfolds a compact 3-axis smartphone gimbal (`@PRODUCT_REFERENCE`), snaps the magnetic phone clamp onto the motor arm, and begins a smooth walking pan.

## Creative Objective

Demonstrate zero-calibration magnetic balance and effortless handheld stabilization.

## Why This Concept Works

Beginners avoid gimbals out of setup fear; showing a one-snap magnetic lock removes that barrier immediately.

## Visual Hook

A palm-sized folded gimbal snaps open magnetically and levels a smartphone horizon smoothly in one fluid wrist turn.

## Required References

- `@PERSON_REFERENCE`: Creator (`@PERSON_REFERENCE`) wearing a crisp cream windbreaker standing along a sunlit park path.
- `@PRODUCT_REFERENCE`: Compact matte-stone folding 3-axis smartphone gimbal (`@PRODUCT_REFERENCE`) with magnetic phone clamp and dark-screened flagship phone attached.
- `@LOCATION_REFERENCE`: Sunlit tree-lined botanical park pathway (`@LOCATION_REFERENCE`) with dappled morning shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator (`@PERSON_REFERENCE`) wearing a crisp cream windbreaker standing along a sunlit park path)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit tree-lined botanical park pathway (`@LOCATION_REFERENCE`) with dappled morning shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact matte-stone folding 3-axis smartphone gimbal (`@PRODUCT_REFERENCE`) with magnetic phone clamp and dark-screened flagship phone attached)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Close medium shot as `@PERSON_REFERENCE` unfolds `@PRODUCT_REFERENCE` and clicks the magnetic smartphone mount cleanly onto the gimbal roll axis.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the gimbal motors engage smoothly as `@PERSON_REFERENCE` walks forward along the sunlit path holding `@PRODUCT_REFERENCE` rock-steady.

## Main Production Prompt

### A. Video Objective
Demonstrate zero-calibration magnetic balance and effortless handheld stabilization.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Creator (`@PERSON_REFERENCE`) wearing a crisp cream windbreaker standing along a sunlit park path interacting naturally with Compact matte-stone folding 3-axis smartphone gimbal (`@PRODUCT_REFERENCE`) with magnetic phone clamp and dark-screened flagship phone attached.

### D. Environment, Physical Geography & Prop Continuity
Sunlit tree-lined botanical park pathway (`@LOCATION_REFERENCE`) with dappled morning shadows. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens at 24fps, smooth backward walking follow.

### F. Lighting
Fresh morning park sunbeams (5000K) dappled through green canopy leaves.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Close medium shot as `@PERSON_REFERENCE` unfolds `@PRODUCT_REFERENCE` and clicks the magnetic smartphone mount cleanly onto the gimbal roll axis.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the gimbal motors engage smoothly as `@PERSON_REFERENCE` walks forward along the sunlit path holding `@PRODUCT_REFERENCE` rock-steady.

### H. Audio
Crisp magnetic clamp click, subtle brushless motor initialization chime, and gentle morning park birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked drooping phone mount, extra gimbal arms, garbled screen UI, or distorted fingers.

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
- **Duration:** 15 seconds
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
