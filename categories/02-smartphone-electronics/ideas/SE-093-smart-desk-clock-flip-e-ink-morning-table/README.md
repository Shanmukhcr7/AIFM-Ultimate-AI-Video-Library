# SE-093: The Anodized E-Ink Flip Desk Clock Morning Turn

Category: Smartphone and Electronics Advertisements
Subcategory: Desk Peripherals & Calm Tech
Concept ID: SE-093
Target Audience: Deep-work practitioners, students, and minimalists aged 20–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit birch desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tips a bead-blasted aluminum E-Ink focus timer (`@PRODUCT_REFERENCE`) smoothly 90 degrees onto its side edge to start a calm distraction-free work sprint.

## Creative Objective

Show physical distraction-free focus hardware replacing phone-based timers.

## Why This Concept Works

Flipping a physical aluminum block to enter deep work creates an immediate, shareable habit ritual.

## Visual Hook

Fingertips rotate a sleek wedge-shaped aluminum desk timer onto its side—switching effortlessly into deep-work focus mode without touching a smartphone.

## Required References

- `@PERSON_REFERENCE`: Creator's hand (`@PERSON_REFERENCE`) wearing a clean cream cotton sweater cuff.
- `@PRODUCT_REFERENCE`: Minimalist wedge-shaped bead-blasted aluminum desk timer (`@PRODUCT_REFERENCE`) with paper-like matte E-Ink face (clean abstract minimal dial, zero garbled text).
- `@LOCATION_REFERENCE`: Sunlit Scandinavian birch home-office desk (`@LOCATION_REFERENCE`) beside a ceramic tea mug and closed notebook.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator's hand (`@PERSON_REFERENCE`) wearing a clean cream cotton sweater cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Scandinavian birch home-office desk (`@LOCATION_REFERENCE`) beside a ceramic tea mug and closed notebook)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist wedge-shaped bead-blasted aluminum desk timer (`@PRODUCT_REFERENCE`) with paper-like matte E-Ink face (clean abstract minimal dial, zero garbled text))
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up of `@PRODUCT_REFERENCE` resting upright beside a ceramic mug on the sunlit birch desk.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rotates `@PRODUCT_REFERENCE` smoothly 90 degrees onto its side edge and withdraws their hand cleanly.

## Main Production Prompt

### A. Video Objective
Show physical distraction-free focus hardware replacing phone-based timers.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Creator's hand (`@PERSON_REFERENCE`) wearing a clean cream cotton sweater cuff interacting naturally with Minimalist wedge-shaped bead-blasted aluminum desk timer (`@PRODUCT_REFERENCE`) with paper-like matte E-Ink face (clean abstract minimal dial, zero garbled text).

### D. Environment, Physical Geography & Prop Continuity
Sunlit Scandinavian birch home-office desk (`@LOCATION_REFERENCE`) beside a ceramic tea mug and closed notebook. Fixed spatial positions throughout.

### E. Cinematography
50mm tabletop cinema lens at 24fps, gentle slow push-in.

### F. Lighting
Warm morning window sunbeams (4700K) grazing pale birch wood and bead-blasted aluminum.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up of `@PRODUCT_REFERENCE` resting upright beside a ceramic mug on the sunlit birch desk.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rotates `@PRODUCT_REFERENCE` smoothly 90 degrees onto its side edge and withdraws their hand cleanly.

### H. Audio
Soft cork-base turn on birch wood, gentle tactile chime pip, and peaceful morning room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh glowing blue LCD screen, garbled tiny timer digits, extra buttons, or distorted fingers.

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

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
