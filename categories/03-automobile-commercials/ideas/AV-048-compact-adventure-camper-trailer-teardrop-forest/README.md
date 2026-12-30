# AV-048: The Brushed-Aluminum Teardrop Camper Galley Hatch Lift

Category: Automobile and Vehicle Commercials
Subcategory: Camper Trailers & Overlanding
Concept ID: AV-048
Target Audience: Weekend campers, minimalist travelers, and outdoor couples aged 25–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked in a golden morning pine clearing (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unlocks the rear hatch of a compact riveted-aluminum teardrop trailer (`@PRODUCT_REFERENCE`) and swings it smoothly upward on gas struts to reveal a tidy birch galley.

## Creative Objective

Show compact tow-behind adventure comfort that fits any small SUV.

## Why This Concept Works

Teardrop rear galley reveals deliver cozy tiny-house delight inside rugged brushed aluminum.

## Visual Hook

Fingertips pop a curved riveted-aluminum teardrop trailer hatch—revealing a cozy built-in birch camp kitchen in golden pine sunlight.

## Required References

- `@PERSON_REFERENCE`: Camper (`@PERSON_REFERENCE`) wearing a warm terracotta flannel overshirt and sturdy hiking boots.
- `@PRODUCT_REFERENCE`: Compact riveted brushed-aluminum aerodynamic teardrop camp trailer (`@PRODUCT_REFERENCE`) with curved rear galley hatch opening onto a clean birch camp kitchen.
- `@LOCATION_REFERENCE`: Sunlit pine-needle forest clearing (`@LOCATION_REFERENCE`) in crisp golden morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Camper (`@PERSON_REFERENCE`) wearing a warm terracotta flannel overshirt and sturdy hiking boots)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pine-needle forest clearing (`@LOCATION_REFERENCE`) in crisp golden morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact riveted brushed-aluminum aerodynamic teardrop camp trailer (`@PRODUCT_REFERENCE`) with curved rear galley hatch opening onto a clean birch camp kitchen)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium 35mm shot as `@PERSON_REFERENCE` twists the rear chrome T-handle latch on `@PRODUCT_REFERENCE` cleanly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the curved aluminum rear hatch rises smoothly on gas struts, illuminating the tidy warm birch camp galley inside.

## Main Production Prompt

### A. Video Objective
Show compact tow-behind adventure comfort that fits any small SUV.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Camper (`@PERSON_REFERENCE`) wearing a warm terracotta flannel overshirt and sturdy hiking boots interacting naturally with Compact riveted brushed-aluminum aerodynamic teardrop camp trailer (`@PRODUCT_REFERENCE`) with curved rear galley hatch opening onto a clean birch camp kitchen.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pine-needle forest clearing (`@LOCATION_REFERENCE`) in crisp golden morning light. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens at rear three-quarter angle, 24fps, warm morning pacing.

### F. Lighting
Warm golden morning sunbeams (4400K) slicing through tall pines onto riveted aluminum and birch wood.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium 35mm shot as `@PERSON_REFERENCE` twists the rear chrome T-handle latch on `@PRODUCT_REFERENCE` cleanly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the curved aluminum rear hatch rises smoothly on gas struts, illuminating the tidy warm birch camp galley inside.

### H. Audio
Crisp chrome T-handle click, smooth damped gas-strut lift hiss, and gentle morning pine breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked falling hatch, messy cluttered pots falling out, garbled trailer badges, or distorted hands.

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
