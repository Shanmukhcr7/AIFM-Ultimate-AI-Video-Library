# SE-033: The Brushed-Steel Smart Thermostat Precision Dial Turn

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home Technology
Concept ID: SE-033
Target Audience: Modern homeowners and smart-home renovators aged 28–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sunlit limewash hallway (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` reaches up and turns the knurled stainless-steel bezel of a circular smart thermostat (`@PRODUCT_REFERENCE`) smoothly by a quarter turn.

## Creative Objective

Highlight physical watch-grade craftsmanship over cheap plastic smart-home panels.

## Why This Concept Works

Tactile knurled metal rotation communicates luxury home hardware faster than any app screenshot.

## Visual Hook

Fingertips rotate a heavy knurled stainless-steel wall dial with crisp watch-grade tactile clicks.

## Required References

- `@PERSON_REFERENCE`: Homeowner's hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere sleeve cuff.
- `@PRODUCT_REFERENCE`: Circular brushed-stainless-steel smart wall thermostat (`@PRODUCT_REFERENCE`) with knurled rotating outer bezel and dark smoked-glass center (display off).
- `@LOCATION_REFERENCE`: Minimalist warm limewash plaster hallway wall (`@LOCATION_REFERENCE`) bathed in soft morning window light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Homeowner's hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist warm limewash plaster hallway wall (`@LOCATION_REFERENCE`) bathed in soft morning window light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Circular brushed-stainless-steel smart wall thermostat (`@PRODUCT_REFERENCE`) with knurled rotating outer bezel and dark smoked-glass center (display off))
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 85mm close-up of `@PRODUCT_REFERENCE` mounted flush on the limewash wall as `@PERSON_REFERENCE` enters frame and grips the knurled steel ring.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rotates the brushed-steel bezel smoothly clockwise and withdraws their hand cleanly.

## Main Production Prompt

### A. Video Objective
Highlight physical watch-grade craftsmanship over cheap plastic smart-home panels.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Homeowner's hand (`@PERSON_REFERENCE`) wearing a clean cream cashmere sleeve cuff interacting naturally with Circular brushed-stainless-steel smart wall thermostat (`@PRODUCT_REFERENCE`) with knurled rotating outer bezel and dark smoked-glass center (display off).

### D. Environment, Physical Geography & Prop Continuity
Minimalist warm limewash plaster hallway wall (`@LOCATION_REFERENCE`) bathed in soft morning window light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at wall eye-level, 24fps, shallow depth of field.

### F. Lighting
Soft warm morning side-light (4800K) grazing the limewash plaster texture and brushed steel knurling.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 85mm close-up of `@PRODUCT_REFERENCE` mounted flush on the limewash wall as `@PERSON_REFERENCE` enters frame and grips the knurled steel ring.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rotates the brushed-steel bezel smoothly clockwise and withdraws their hand cleanly.

### H. Audio
Precision micro-detent mechanical dial clicks and quiet home hallway ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled digital numbers on glass, warped circular bezel, extra fingers, or flickering wall texture.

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
