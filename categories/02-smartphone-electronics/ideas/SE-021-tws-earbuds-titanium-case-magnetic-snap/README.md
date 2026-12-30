# SE-021: The Anodized Earbuds Case One-Handed Magnetic Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Audio & Earbuds
Concept ID: SE-021
Target Audience: Daily commuters, audiophiles, and minimalist buyers aged 18–42
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Held in one hand over a minimalist concrete ledge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flips open a brushed-titanium earbuds case (`@PRODUCT_REFERENCE`) to reveal the nestled matte earbuds, then snaps the precision lid shut.

## Creative Objective

Sell pocketable pebble ergonomics and jewel-like hinge precision.

## Why This Concept Works

Every TWS buyer judges build quality by lid weight and magnetic snap sound; visualizing that tactile moment builds instant desire.

## Visual Hook

Macro shot of a pebble-smooth titanium case flipping open with effortless one-handed thumb tension and snapping shut cleanly.

## Required References

- `@PERSON_REFERENCE`: Stylishly dressed commuter (`@PERSON_REFERENCE`) wearing a tailored charcoal wool coat cuff.
- `@PRODUCT_REFERENCE`: Pebble-shaped brushed-titanium wireless earbuds charging case (`@PRODUCT_REFERENCE`) with precision milled lid seam and nestled matte-black earbuds inside.
- `@LOCATION_REFERENCE`: Minimalist brushed concrete architectural ledge (`@LOCATION_REFERENCE`) bathed in crisp overcast morning daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Stylishly dressed commuter (`@PERSON_REFERENCE`) wearing a tailored charcoal wool coat cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist brushed concrete architectural ledge (`@LOCATION_REFERENCE`) bathed in crisp overcast morning daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pebble-shaped brushed-titanium wireless earbuds charging case (`@PRODUCT_REFERENCE`) with precision milled lid seam and nestled matte-black earbuds inside)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro as `@PERSON_REFERENCE`'s thumb smoothly flips open the lid of `@PRODUCT_REFERENCE`, revealing the sculpted matte-black earbuds seated inside.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` closes the lid cleanly with one crisp magnetic snap and rests `@PRODUCT_REFERENCE` onto the concrete ledge.

## Main Production Prompt

### A. Video Objective
Sell pocketable pebble ergonomics and jewel-like hinge precision.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Stylishly dressed commuter (`@PERSON_REFERENCE`) wearing a tailored charcoal wool coat cuff interacting naturally with Pebble-shaped brushed-titanium wireless earbuds charging case (`@PRODUCT_REFERENCE`) with precision milled lid seam and nestled matte-black earbuds inside.

### D. Environment, Physical Geography & Prop Continuity
Minimalist brushed concrete architectural ledge (`@LOCATION_REFERENCE`) bathed in crisp overcast morning daylight. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 24fps, slight handheld micro-stability, shallow background bokeh.

### F. Lighting
Clean overcast architectural daylight (5600K) creating silky specular wrap around the pebble curve.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro as `@PERSON_REFERENCE`'s thumb smoothly flips open the lid of `@PRODUCT_REFERENCE`, revealing the sculpted matte-black earbuds seated inside.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` closes the lid cleanly with one crisp magnetic snap and rests `@PRODUCT_REFERENCE` onto the concrete ledge.

### H. Audio
Precision damped hinge whisper followed by a crisp magnetic lid snap and soft concrete placement tap. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid extra earbuds, misaligned lid seam, distorted thumb, or plastic toy sheen.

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
