# SE-016: The Curved Ultrawide OLED Monitor Studio Desk Sweep

Category: Smartphone and Electronics Advertisements
Subcategory: Displays & Monitors
Concept ID: SE-016
Target Audience: Video editors, 3D artists, and PC workstation builders aged 20–42
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A motorized cinema camera sweeps smoothly around an ultra-thin curved OLED monitor (`@PRODUCT_REFERENCE`) resting on a walnut desk (`@LOCATION_REFERENCE`), emphasizing razor-thin panel depth and clean desk symmetry.

## Creative Objective

Showcase industrial display thinness, OLED contrast, and minimal workstation aesthetics.

## Why This Concept Works

Starting on the razor-thin edge profile creates an immediate spatial surprise before revealing the curved screen.

## Visual Hook

Razor-thin 4mm OLED panel edge sweeps past camera in silhouette before revealing the gentle curve and warm ambient wall glow.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-thin curved 34-inch OLED monitor (`@PRODUCT_REFERENCE`) on a sculpted brushed-aluminum stand, screen displaying a clean dark abstract gradient wave with zero UI text.
- `@LOCATION_REFERENCE`: Minimalist walnut wood editing desk (`@LOCATION_REFERENCE`) against a dark acoustic-slat studio wall with warm bias lighting behind the panel.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist walnut wood editing desk (`@LOCATION_REFERENCE`) against a dark acoustic-slat studio wall with warm bias lighting behind the panel)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-thin curved 34-inch OLED monitor (`@PRODUCT_REFERENCE`) on a sculpted brushed-aluminum stand, screen displaying a clean dark abstract gradient wave with zero UI text)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth lateral arc starting parallel to the razor-thin side bezel of `@PRODUCT_REFERENCE`, gliding toward a 45-degree front view as warm wall bias light illuminates the acoustic wood slats.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow settling dolly-back framing the full walnut desk and `@PRODUCT_REFERENCE` centered in clean workstation symmetry.

## Main Production Prompt

### A. Video Objective
Showcase industrial display thinness, OLED contrast, and minimal workstation aesthetics.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-thin curved 34-inch OLED monitor (`@PRODUCT_REFERENCE`) on a sculpted brushed-aluminum stand, screen displaying a clean dark abstract gradient wave with zero UI text.

### D. Environment, Physical Geography & Prop Continuity
Minimalist walnut wood editing desk (`@LOCATION_REFERENCE`) against a dark acoustic-slat studio wall with warm bias lighting behind the panel. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema prime on smooth curved slider, 24fps, continuous fluid lateral arc.

### F. Lighting
Warm 3200K bias light behind monitor + cool subtle overhead key tracing the brushed-aluminum neck.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth lateral arc starting parallel to the razor-thin side bezel of `@PRODUCT_REFERENCE`, gliding toward a 45-degree front view as warm wall bias light illuminates the acoustic wood slats.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow settling dolly-back framing the full walnut desk and `@PRODUCT_REFERENCE` centered in clean workstation symmetry.

### H. Audio
Clean low studio room tone with subtle futuristic air whoosh on the camera arc. No music, no voiceover.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid garbled monitor UI text, warped monitor curve, floating stand base, flickering screen wave, or cluttered cables.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
