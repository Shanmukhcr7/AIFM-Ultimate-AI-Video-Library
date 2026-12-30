# SE-041: The Razor-Thin Tandem OLED Pro Tablet Studio Desk Tilt

Category: Smartphone and Electronics Advertisements
Subcategory: Tablets & Mobile Workstations
Concept ID: SE-041
Target Audience: Creative directors, illustrators, and mobile pros aged 22–48
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Floating cleanly on a cantilevered aluminum magnetic stand atop a pale concrete studio table (`@LOCATION_REFERENCE`), a razor-thin pro tablet (`@PRODUCT_REFERENCE`) tilts smoothly upward through 20 degrees as crisp window light sweeps its chamfer.

## Creative Objective

Communicate impossible industrial thinness and cantilevered stand stability.

## Why This Concept Works

Starting on a wafer-thin side edge creates immediate visual awe without needing any on-screen graphics.

## Visual Hook

Side-edge macro reveals a 5.1mm aluminum tablet chassis hovering cleanly on a cantilevered magnetic hinge.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-thin 5.1mm anodized space-black aluminum pro tablet (`@PRODUCT_REFERENCE`) floating in a cantilevered brushed-aluminum magnetic stand, screen dark/off.
- `@LOCATION_REFERENCE`: Clean pale architectural concrete studio table (`@LOCATION_REFERENCE`) with soft window shadow stripes.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean pale architectural concrete studio table (`@LOCATION_REFERENCE`) with soft window shadow stripes)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-thin 5.1mm anodized space-black aluminum pro tablet (`@PRODUCT_REFERENCE`) floating in a cantilevered brushed-aluminum magnetic stand, screen dark/off)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Razor-sharp 85mm side profile of `@PRODUCT_REFERENCE` showing the 5.1mm space-black aluminum edge as the camera glides smoothly toward three-quarter front.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` tilts smoothly upward by 20 degrees on its cantilevered stand hinge and holds rock-steady.

## Main Production Prompt

### A. Video Objective
Communicate impossible industrial thinness and cantilevered stand stability.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-thin 5.1mm anodized space-black aluminum pro tablet (`@PRODUCT_REFERENCE`) floating in a cantilevered brushed-aluminum magnetic stand, screen dark/off.

### D. Environment, Physical Geography & Prop Continuity
Clean pale architectural concrete studio table (`@LOCATION_REFERENCE`) with soft window shadow stripes. Fixed spatial positions throughout.

### E. Cinematography
85mm cinema lens on smooth motorized slider, 24fps, profile-to-three-quarter arc.

### F. Lighting
Soft architectural daylight (5300K) casting clean diagonal shadow lines across pale concrete.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Razor-sharp 85mm side profile of `@PRODUCT_REFERENCE` showing the 5.1mm space-black aluminum edge as the camera glides smoothly toward three-quarter front.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` tilts smoothly upward by 20 degrees on its cantilevered stand hinge and holds rock-steady.

### H. Audio
Subtle precision hinge tension whisper and quiet architectural room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bent aluminum tablet, wobbly hinge, garbled screen UI text, or shifting shadow stripes.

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
