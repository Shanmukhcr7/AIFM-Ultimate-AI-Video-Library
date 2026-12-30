# SE-072: The Pocket Anodized Laser Distance Meter Studio Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Pro Tools & Smart Measuring
Concept ID: SE-072
Target Audience: Interior architects, contractors, and DIY renovators aged 24–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit raw-plaster loft (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rests a thumb-sized titanium laser distance meter (`@PRODUCT_REFERENCE`) flush against a timber doorframe and presses the tactile button to project a tiny red pinpoint across the opposite plaster wall.

## Creative Objective

Show pocketable architectural precision replacing bulky tape measures.

## Why This Concept Works

Every renovator and architect immediately grasps the speed of a single-button laser measurement.

## Visual Hook

Fingertips press a thumb-sized titanium prism flush against a plaster corner—casting one razor-crisp tiny red laser dot across the room.

## Required References

- `@PERSON_REFERENCE`: Interior architect's hand (`@PERSON_REFERENCE`) wearing a crisp slate linen blazer cuff.
- `@PRODUCT_REFERENCE`: Thumb-sized brushed-titanium pocket laser distance meter (`@PRODUCT_REFERENCE`) with recessed optical aperture and single knurled measure button.
- `@LOCATION_REFERENCE`: Sunlit minimalist raw-plaster loft room (`@LOCATION_REFERENCE`) with clean oak baseboard and architectural window.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Interior architect's hand (`@PERSON_REFERENCE`) wearing a crisp slate linen blazer cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist raw-plaster loft room (`@LOCATION_REFERENCE`) with clean oak baseboard and architectural window)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thumb-sized brushed-titanium pocket laser distance meter (`@PRODUCT_REFERENCE`) with recessed optical aperture and single knurled measure button)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` seats the flat rear edge of `@PRODUCT_REFERENCE` flush against the oak doorframe.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` clicks the single knurled button as a crisp tiny red laser dot illuminates cleanly on the opposite plaster wall.

## Main Production Prompt

### A. Video Objective
Show pocketable architectural precision replacing bulky tape measures.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Interior architect's hand (`@PERSON_REFERENCE`) wearing a crisp slate linen blazer cuff interacting naturally with Thumb-sized brushed-titanium pocket laser distance meter (`@PRODUCT_REFERENCE`) with recessed optical aperture and single knurled measure button.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist raw-plaster loft room (`@LOCATION_REFERENCE`) with clean oak baseboard and architectural window. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at doorframe height, 24fps, slight smooth push-in.

### F. Lighting
Soft natural architectural daylight (5200K) grazing raw plaster texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` seats the flat rear edge of `@PRODUCT_REFERENCE` flush against the oak doorframe.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` clicks the single knurled button as a crisp tiny red laser dot illuminates cleanly on the opposite plaster wall.

### H. Audio
Crisp tactile micro-switch click, gentle measurement beep tone, and quiet empty loft ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant sci-fi laser beams, garbled OLED measurement numbers, extra buttons, or distorted fingers.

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
