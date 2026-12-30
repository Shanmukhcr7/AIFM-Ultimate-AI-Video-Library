# AV-091: The Whisper-Quiet Flagship EV Cobblestone Serenity

Category: Automobile and Vehicle Commercials
Subcategory: Luxury EV & Acoustic Engineering
Concept ID: AV-091
Target Audience: Luxury SUV buyers and urban commuters aged 32–62
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Gliding smoothly down a historic stone-cobble avenue (`@LOCATION_REFERENCE`), a matte-champagne electric flagship SUV (`@PRODUCT_REFERENCE`) absorbs uneven cobbles effortlessly in its wheel travel while its body stays serene and level.

## Creative Objective

Visually prove active air-suspension isolation and acoustic tire refinement.

## Why This Concept Works

Watching tires chatter lightly over real stone cobbles while the upper body stays glass-smooth sells ride quality instantly.

## Visual Hook

Low wheel-level gimbal tracking shot shows 22-inch tires absorbing rough stone cobbles smoothly while the champagne body floats level.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted matte-champagne flagship electric SUV (`@PRODUCT_REFERENCE`) with adaptive air suspension and acoustic-foam-lined 22-inch alloy wheels.
- `@LOCATION_REFERENCE`: Historic rough stone-cobble morning avenue (`@LOCATION_REFERENCE`) lined with tall plane trees.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Historic rough stone-cobble morning avenue (`@LOCATION_REFERENCE`) lined with tall plane trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted matte-champagne flagship electric SUV (`@PRODUCT_REFERENCE`) with adaptive air suspension and acoustic-foam-lined 22-inch alloy wheels)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm tracking shot beside the front wheel of `@PRODUCT_REFERENCE` rolling over textured stone cobbles.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle upward tilt confirms the upper champagne body gliding glass-level through sunlit tree shadows.

## Main Production Prompt

### A. Video Objective
Visually prove active air-suspension isolation and acoustic tire refinement.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted matte-champagne flagship electric SUV (`@PRODUCT_REFERENCE`) with adaptive air suspension and acoustic-foam-lined 22-inch alloy wheels.

### D. Environment, Physical Geography & Prop Continuity
Historic rough stone-cobble morning avenue (`@LOCATION_REFERENCE`) lined with tall plane trees. Fixed spatial positions throughout.

### E. Cinematography
50mm low wheel-arch tracking rig rolling smoothly alongside the front wheel, 24fps.

### F. Lighting
Warm morning plane-tree sunlight (4900K) grazing matte-champagne fenders and stone cobbles.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm tracking shot beside the front wheel of `@PRODUCT_REFERENCE` rolling over textured stone cobbles.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle upward tilt confirms the upper champagne body gliding glass-level through sunlit tree shadows.

### H. Audio
Soft muted pneumatic rubber thump-thump over stone cobbles and whisper-quiet electric glide. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bouncy rigid body shake, warped spinning rims, garbled street signs, or floating wheels.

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
