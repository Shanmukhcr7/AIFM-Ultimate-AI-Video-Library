# SE-020: The Compact 140W GaN Charger Minimalist Desk Snap-In

Category: Smartphone and Electronics Advertisements
Subcategory: Power & Charging
Concept ID: SE-020
Target Audience: Digital nomads, tech minimalists, and laptop travelers aged 22–45
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a calm travertine hotel desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unfolds the prongs of a palm-sized 140W GaN charger (`@PRODUCT_REFERENCE`) and inserts the braided USB-C connector cleanly in one fluid motion.

## Creative Objective

Highlight ultra-compact travel size and tidy single-cable power delivery.

## Why This Concept Works

Tactile plug-and-snap simplicity contrasts sharply against bulky multi-brick laptop chargers.

## Visual Hook

Fingertips snap folding prongs open with crisp precision and plug the compact GaN block cleanly into a recessed wall outlet.

## Required References

- `@PERSON_REFERENCE`: Minimalist traveler (`@PERSON_REFERENCE`) wearing a clean heather-grey knit cuff.
- `@PRODUCT_REFERENCE`: Palm-sized matte-silver 140W GaN wall charger (`@PRODUCT_REFERENCE`) with folding prongs and matching woven-nylon USB-C cable.
- `@LOCATION_REFERENCE`: Clean travertine hotel desk with recessed matte-black power outlet (`@LOCATION_REFERENCE`) in soft morning daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Minimalist traveler (`@PERSON_REFERENCE`) wearing a clean heather-grey knit cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean travertine hotel desk with recessed matte-black power outlet (`@LOCATION_REFERENCE`) in soft morning daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized matte-silver 140W GaN wall charger (`@PRODUCT_REFERENCE`) with folding prongs and matching woven-nylon USB-C cable)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Close-up desk shot as `@PERSON_REFERENCE` unfolds the prongs of `@PRODUCT_REFERENCE` and presses it firmly into the matte-black desk outlet.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` inserts the braided USB-C plug cleanly into the front port of `@PRODUCT_REFERENCE` with a crisp mechanical seat.

## Main Production Prompt

### A. Video Objective
Highlight ultra-compact travel size and tidy single-cable power delivery.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Minimalist traveler (`@PERSON_REFERENCE`) wearing a clean heather-grey knit cuff interacting naturally with Palm-sized matte-silver 140W GaN wall charger (`@PRODUCT_REFERENCE`) with folding prongs and matching woven-nylon USB-C cable.

### D. Environment, Physical Geography & Prop Continuity
Clean travertine hotel desk with recessed matte-black power outlet (`@LOCATION_REFERENCE`) in soft morning daylight. Fixed spatial positions throughout.

### E. Cinematography
50mm macro prime at 24fps on tripod slider, crisp eye-level desk framing.

### F. Lighting
Soft diffused natural window light (5000K) with clean metallic sheen on the anodized aluminum housing.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Close-up desk shot as `@PERSON_REFERENCE` unfolds the prongs of `@PRODUCT_REFERENCE` and presses it firmly into the matte-black desk outlet.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` inserts the braided USB-C plug cleanly into the front port of `@PRODUCT_REFERENCE` with a crisp mechanical seat.

### H. Audio
Crisp metal prong click, solid outlet seating sound, and clean USB-C click foley. No music, no dialogue.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid bent prongs, extra USB ports appearing, loose floating cable, or distorted fingers.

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
