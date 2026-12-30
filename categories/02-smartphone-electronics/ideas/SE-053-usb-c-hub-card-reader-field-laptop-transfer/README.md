# SE-053: The Machined SD Express Reader Field-Transfer Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Storage & Creator Peripherals
Concept ID: SE-053
Target Audience: Travel photographers, drone pilots, and documentary editors aged 20–45
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a misty camper-van table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` inserts a camera memory card smoothly into a CNC-aluminum card reader (`@PRODUCT_REFERENCE`) and plugs its captive braided USB-C tail into a matte laptop.

## Creative Objective

Highlight rugged field reliability and instant camera-to-laptop ingest workflow.

## Why This Concept Works

Every outdoor shooter knows the relief of rugged card ingestion without fragile plastic dongles.

## Visual Hook

A full-size camera memory card slides cleanly into a pocket gunmetal reader with one crisp spring-loaded click.

## Required References

- `@PERSON_REFERENCE`: Field editor's hands (`@PERSON_REFERENCE`) wearing an olive fleece sleeve cuff.
- `@PRODUCT_REFERENCE`: Pocket-sized gunmetal CNC-aluminum SD & CFexpress card reader (`@PRODUCT_REFERENCE`) with recessed captive braided USB-C tail.
- `@LOCATION_REFERENCE`: Weathered cedar camper-van folding table (`@LOCATION_REFERENCE`) overlooking misty morning pine woods.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Field editor's hands (`@PERSON_REFERENCE`) wearing an olive fleece sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Weathered cedar camper-van folding table (`@LOCATION_REFERENCE`) overlooking misty morning pine woods)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pocket-sized gunmetal CNC-aluminum SD & CFexpress card reader (`@PRODUCT_REFERENCE`) with recessed captive braided USB-C tail)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` seats the memory card firmly into `@PRODUCT_REFERENCE` until it clicks flush.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` plugs the braided USB-C tail of `@PRODUCT_REFERENCE` cleanly into the side port of the dark laptop.

## Main Production Prompt

### A. Video Objective
Highlight rugged field reliability and instant camera-to-laptop ingest workflow.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Field editor's hands (`@PERSON_REFERENCE`) wearing an olive fleece sleeve cuff interacting naturally with Pocket-sized gunmetal CNC-aluminum SD & CFexpress card reader (`@PRODUCT_REFERENCE`) with recessed captive braided USB-C tail.

### D. Environment, Physical Geography & Prop Continuity
Weathered cedar camper-van folding table (`@LOCATION_REFERENCE`) overlooking misty morning pine woods. Fixed spatial positions throughout.

### E. Cinematography
50mm tabletop macro at 24fps, crisp slight dolly settle.

### F. Lighting
Cool diffused misty forest morning daylight (5600K) grazing brushed metal chamfers.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` seats the memory card firmly into `@PRODUCT_REFERENCE` until it clicks flush.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` plugs the braided USB-C tail of `@PRODUCT_REFERENCE` cleanly into the side port of the dark laptop.

### H. Audio
Crisp spring-loaded SD card click, USB-C seat sound, and quiet misty forest morning breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bent memory cards, garbled card label text, loose tangled wires, or extra ports.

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
