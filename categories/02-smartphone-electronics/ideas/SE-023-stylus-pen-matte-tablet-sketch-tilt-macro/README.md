# SE-023: The Magnetic Stylus Pen Tilt-Angle Macro on Matte Glass

Category: Smartphone and Electronics Advertisements
Subcategory: Creative Peripherals
Concept ID: SE-023
Target Audience: Digital illustrators, industrial designers, and architecture students aged 18–38
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In an extreme studio macro on a light-ash desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides a hexagonal matte-white stylus (`@PRODUCT_REFERENCE`) at a 40-degree shading tilt across frosted tablet glass.

## Creative Objective

Communicate zero-latency nib precision and tactile paper-like surface resistance.

## Why This Concept Works

Artists immediately recognize the feel of a drawing surface from close-up nib angle and subtle surface texture.

## Visual Hook

Extreme macro of a fine stylus nib sweeping across textured matte glass with audible paper-like friction.

## Required References

- `@PERSON_REFERENCE`: Illustrator's hand (`@PERSON_REFERENCE`) with clean natural skin texture and dark linen sleeve cuff.
- `@PRODUCT_REFERENCE`: Matte-white hexagonal digital stylus pen (`@PRODUCT_REFERENCE`) with fine titanium nib resting on a frosted matte-glass drawing tablet.
- `@LOCATION_REFERENCE`: Clean light-ash studio desk (`@LOCATION_REFERENCE`) under soft north-facing skylight illumination.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Illustrator's hand (`@PERSON_REFERENCE`) with clean natural skin texture and dark linen sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean light-ash studio desk (`@LOCATION_REFERENCE`) under soft north-facing skylight illumination)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-white hexagonal digital stylus pen (`@PRODUCT_REFERENCE`) with fine titanium nib resting on a frosted matte-glass drawing tablet)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low-angle 85mm macro tracking the fine nib of `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE` glides it in smooth sweeping arcs across the frosted glass surface.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts `@PRODUCT_REFERENCE` cleanly onto its magnetic flat edge and snaps it onto the top rail of the tablet.

## Main Production Prompt

### A. Video Objective
Communicate zero-latency nib precision and tactile paper-like surface resistance.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Illustrator's hand (`@PERSON_REFERENCE`) with clean natural skin texture and dark linen sleeve cuff interacting naturally with Matte-white hexagonal digital stylus pen (`@PRODUCT_REFERENCE`) with fine titanium nib resting on a frosted matte-glass drawing tablet.

### D. Environment, Physical Geography & Prop Continuity
Clean light-ash studio desk (`@LOCATION_REFERENCE`) under soft north-facing skylight illumination. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at low 15-degree angle to the tablet surface, 24fps, razor-thin focus plane.

### F. Lighting
Soft north-facing studio skylight (5400K) skimming across the frosted matte glass grain.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low-angle 85mm macro tracking the fine nib of `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE` glides it in smooth sweeping arcs across the frosted glass surface.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts `@PRODUCT_REFERENCE` cleanly onto its magnetic flat edge and snaps it onto the top rail of the tablet.

### H. Audio
Crisp authentic paper-like nib whisper across frosted glass followed by a clean magnetic side-rail click. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid bent stylus shaft, jittery nib teleporting, garbled tablet screen text, or extra fingers.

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
- **Duration:** 10 seconds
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
