# SE-085: The Flush Corner-Hugger USB-C Hub Tablet Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Tablets & Mobile Workstations
Concept ID: SE-085
Target Audience: Tablet photographers, students, and mobile editors aged 18–42
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit oak desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides an L-shaped machined aluminum hub (`@PRODUCT_REFERENCE`) cleanly onto the rounded corner of a pro tablet until it sits flush with the chassis.

## Creative Objective

Show seamless industrial-matched port expansion with zero dongle clutter.

## Why This Concept Works

Dangling plastic hubs ruin sleek tablet setups; a flush corner-matched aluminum snap sells itself instantly.

## Visual Hook

An L-shaped aluminum hub hugs the rounded corner of a pro tablet flush—looking like factory-machined hardware with zero dangling dongle.

## Required References

- `@PERSON_REFERENCE`: Creator's hand (`@PERSON_REFERENCE`) wearing a clean heather-grey crewneck cuff.
- `@PRODUCT_REFERENCE`: L-shaped space-grey machined aluminum corner-hugging USB-C hub (`@PRODUCT_REFERENCE`) with SD slot and single flush USB-C plug.
- `@LOCATION_REFERENCE`: Minimalist sunlit studio oak desk (`@LOCATION_REFERENCE`) with space-grey pro tablet resting flat (screen dark/off).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator's hand (`@PERSON_REFERENCE`) wearing a clean heather-grey crewneck cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit studio oak desk (`@LOCATION_REFERENCE`) with space-grey pro tablet resting flat (screen dark/off))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (L-shaped space-grey machined aluminum corner-hugging USB-C hub (`@PRODUCT_REFERENCE`) with SD slot and single flush USB-C plug)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns `@PRODUCT_REFERENCE` with the corner USB-C port of the dark pro tablet.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` seats `@PRODUCT_REFERENCE` flush against the curved aluminum corner with zero gap.

## Main Production Prompt

### A. Video Objective
Show seamless industrial-matched port expansion with zero dongle clutter.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Creator's hand (`@PERSON_REFERENCE`) wearing a clean heather-grey crewneck cuff interacting naturally with L-shaped space-grey machined aluminum corner-hugging USB-C hub (`@PRODUCT_REFERENCE`) with SD slot and single flush USB-C plug.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit studio oak desk (`@LOCATION_REFERENCE`) with space-grey pro tablet resting flat (screen dark/off). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 45-degree corner angle, 24fps, crisp metallic seam focus.

### F. Lighting
Soft natural window light (5200K) matching space-grey anodized aluminum sheen across tablet and hub.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns `@PRODUCT_REFERENCE` with the corner USB-C port of the dark pro tablet.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` seats `@PRODUCT_REFERENCE` flush against the curved aluminum corner with zero gap.

### H. Audio
Crisp machined USB-C click and soft anodized aluminum flush contact. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dangling loose cords, mismatched metal colors, garbled port icons, or extra corners.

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
