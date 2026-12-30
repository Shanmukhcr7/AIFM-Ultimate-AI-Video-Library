# SE-038: The Pocket Bi-Color LED Cube Magnetic Rig Snap

Category: Smartphone and Electronics Advertisements
Subcategory: Creator Lighting Gear
Concept ID: SE-038
Target Audience: Mobile videographers, food creators, and solo YouTubers aged 18–40
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a dark studio bench (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` snaps a frosted diffuser onto a pocket aluminum LED cube (`@PRODUCT_REFERENCE`) and dials up warm 3200K output onto a nearby ceramic cup.

## Creative Objective

Demonstrate instant cinematic lighting transformation from a pocket-sized LED.

## Why This Concept Works

Seeing real light spill across a dark scene in real time proves output quality without fake specs.

## Visual Hook

Fingertips turn a tiny knurled brightness wheel, bathing a dark studio tabletop in warm golden-hour key light.

## Required References

- `@PERSON_REFERENCE`: Creator's hand (`@PERSON_REFERENCE`) wearing a clean olive utility sleeve.
- `@PRODUCT_REFERENCE`: Palm-sized CNC-aluminum bi-color LED video light cube (`@PRODUCT_REFERENCE`) with frosted silicone diffuser dome.
- `@LOCATION_REFERENCE`: Moody dark tabletop studio bench (`@LOCATION_REFERENCE`) with ceramic espresso cup positioned as a practical subject.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator's hand (`@PERSON_REFERENCE`) wearing a clean olive utility sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody dark tabletop studio bench (`@LOCATION_REFERENCE`) with ceramic espresso cup positioned as a practical subject)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized CNC-aluminum bi-color LED video light cube (`@PRODUCT_REFERENCE`) with frosted silicone diffuser dome)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Moody close-up as `@PERSON_REFERENCE` seats the frosted silicone diffuser cleanly over `@PRODUCT_REFERENCE` on the dark studio bench.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rolls the side knurled wheel smoothly upward, bathing the ceramic cup in clean warm golden light.

## Main Production Prompt

### A. Video Objective
Demonstrate instant cinematic lighting transformation from a pocket-sized LED.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Creator's hand (`@PERSON_REFERENCE`) wearing a clean olive utility sleeve interacting naturally with Palm-sized CNC-aluminum bi-color LED video light cube (`@PRODUCT_REFERENCE`) with frosted silicone diffuser dome.

### D. Environment, Physical Geography & Prop Continuity
Moody dark tabletop studio bench (`@LOCATION_REFERENCE`) with ceramic espresso cup positioned as a practical subject. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at 24fps, crisp medium close-up capturing both light cube and illuminated cup.

### F. Lighting
Dim moody studio base ambient transitioning smoothly as the pocket LED washes warm 3200K key light across the cup.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Moody close-up as `@PERSON_REFERENCE` seats the frosted silicone diffuser cleanly over `@PRODUCT_REFERENCE` on the dark studio bench.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rolls the side knurled wheel smoothly upward, bathing the ceramic cup in clean warm golden light.

### H. Audio
Soft silicone diffuser pop, crisp knurled dial click, and quiet studio room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh strobing light flicker, extra LED panels, deformed fingers, or garbled rear OLED numbers.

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
