# AV-071: The Sculpted Carbon-Key Console Dock & Cluster Wake

Category: Automobile and Vehicle Commercials
Subcategory: Supercars & Tactile Rituals
Concept ID: AV-071
Target Audience: Exotic car enthusiasts and industrial design fans aged 20–55
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a moody Alcantara hypercar cockpit (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` drops a sculpted carbon key fob (`@PRODUCT_REFERENCE`) flush into its milled console cradle and flips open the red anodized start-button guard.

## Creative Objective

Turn engine ignition into a jet-fighter-inspired mechanical ceremony.

## Why This Concept Works

Key-dock + red safety-guard flip is the ultimate tactile supercar pre-flight hook.

## Visual Hook

A sculpted carbon speed-form key snaps cleanly into a milled aluminum dock—followed by a gloved thumb flipping up a red anodized safety guard.

## Required References

- `@PERSON_REFERENCE`: Driver's hand (`@PERSON_REFERENCE`) wearing a clean black leather driving glove.
- `@PRODUCT_REFERENCE`: Sculpted speed-form matte-carbon & brushed-titanium hypercar key fob (`@PRODUCT_REFERENCE`) dropping cleanly into a milled aluminum center-console dock beside a red flip-guard start switch.
- `@LOCATION_REFERENCE`: Moody Alcantara-and-carbon hypercar cockpit (`@LOCATION_REFERENCE`) lit by subtle warm amber interior accent light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver's hand (`@PERSON_REFERENCE`) wearing a clean black leather driving glove)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody Alcantara-and-carbon hypercar cockpit (`@LOCATION_REFERENCE`) lit by subtle warm amber interior accent light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted speed-form matte-carbon & brushed-titanium hypercar key fob (`@PRODUCT_REFERENCE`) dropping cleanly into a milled aluminum center-console dock beside a red flip-guard start switch)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lowers `@PRODUCT_REFERENCE` smoothly into the milled aluminum console dock until it seats flush.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE`'s gloved thumb flips open the red anodized safety cover and presses the start button cleanly.

## Main Production Prompt

### A. Video Objective
Turn engine ignition into a jet-fighter-inspired mechanical ceremony.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver's hand (`@PERSON_REFERENCE`) wearing a clean black leather driving glove interacting naturally with Sculpted speed-form matte-carbon & brushed-titanium hypercar key fob (`@PRODUCT_REFERENCE`) dropping cleanly into a milled aluminum center-console dock beside a red flip-guard start switch.

### D. Environment, Physical Geography & Prop Continuity
Moody Alcantara-and-carbon hypercar cockpit (`@LOCATION_REFERENCE`) lit by subtle warm amber interior accent light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked above the center console, 24fps, crisp metallic edge focus.

### F. Lighting
Dim moody cockpit ambient (5400K) warmed by subtle amber console accent glow and crisp red anodized metal.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lowers `@PRODUCT_REFERENCE` smoothly into the milled aluminum console dock until it seats flush.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE`'s gloved thumb flips open the red anodized safety cover and presses the start button cleanly.

### H. Audio
Crisp magnetic key-dock click, metallic safety-guard flip snap, and immediate ferocious V12 starter whine roar. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled digital gauge screens, extra start buttons, crooked console switches, or distorted glove fingers.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
