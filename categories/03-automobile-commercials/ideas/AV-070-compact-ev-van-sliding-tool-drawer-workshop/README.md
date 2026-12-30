# AV-070: The Electric Trade Van Under-Floor Sliding Tool Drawer

Category: Automobile and Vehicle Commercials
Subcategory: Commercial & Trade Vehicles
Concept ID: AV-070
Target Audience: Tradespeople, custom woodworkers, and service fleet buyers aged 26–58
Recommended Platform: YouTube Shorts / LinkedIn Video / Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit residential driveway jobsite (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unlatches a heavy-duty under-floor aluminum drawer inside an electric trade van (`@PRODUCT_REFERENCE`) and glides it smoothly out to grab a titanium drill.

## Creative Objective

Show zero-clutter professional trade organization and rapid jobsite readiness.

## Why This Concept Works

Every tradesperson loves laser-cut foam tool drawers gliding silently on heavy ball-bearing slides.

## Visual Hook

Fingertips pull a heavy-duty aluminum under-floor van drawer smoothly out past the bumper—revealing laser-cut foam tool organization.

## Required References

- `@PERSON_REFERENCE`: Craftsman (`@PERSON_REFERENCE`) wearing a clean navy canvas workshirt and rugged leather tool belt.
- `@PRODUCT_REFERENCE`: Clean matte-white electric trade van rear cargo bay (`@PRODUCT_REFERENCE`) fitted with heavy-duty anodized-aluminum full-extension sliding tool drawer.
- `@LOCATION_REFERENCE`: Sunlit modern architectural residential driveway jobsite (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Craftsman (`@PERSON_REFERENCE`) wearing a clean navy canvas workshirt and rugged leather tool belt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern architectural residential driveway jobsite (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean matte-white electric trade van rear cargo bay (`@PRODUCT_REFERENCE`) fitted with heavy-duty anodized-aluminum full-extension sliding tool drawer)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm rear shot as `@PERSON_REFERENCE` squeezes the paddle latch on `@PRODUCT_REFERENCE` and pulls the heavy aluminum drawer smoothly outward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the drawer locks at full extension as `@PERSON_REFERENCE` lifts a compact cordless driver cleanly from its custom foam cutout.

## Main Production Prompt

### A. Video Objective
Show zero-clutter professional trade organization and rapid jobsite readiness.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Craftsman (`@PERSON_REFERENCE`) wearing a clean navy canvas workshirt and rugged leather tool belt interacting naturally with Clean matte-white electric trade van rear cargo bay (`@PRODUCT_REFERENCE`) fitted with heavy-duty anodized-aluminum full-extension sliding tool drawer.

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern architectural residential driveway jobsite (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at bumper-height three-quarter angle, 24fps.

### F. Lighting
Bright crisp morning jobsite sunlight (5100K) illuminating brushed aluminum rails and tidy dark tool foam.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm rear shot as `@PERSON_REFERENCE` squeezes the paddle latch on `@PRODUCT_REFERENCE` and pulls the heavy aluminum drawer smoothly outward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the drawer locks at full extension as `@PERSON_REFERENCE` lifts a compact cordless driver cleanly from its custom foam cutout.

### H. Audio
Crisp heavy ball-bearing drawer slide glide, solid full-extension stop click, and quiet morning driveway ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid messy overflowing tools, crooked sagging drawer, garbled van decals, or distorted hands.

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
