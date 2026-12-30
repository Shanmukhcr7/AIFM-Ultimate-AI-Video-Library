# AV-055: The Matte-Black Camper Awning Quick-Deploy Shade

Category: Automobile and Vehicle Commercials
Subcategory: Overlanding & Camper Gear
Concept ID: AV-055
Target Audience: Overlanders, camper-van travelers, and weekend campers aged 25–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked at a sunlit lakeside turnout (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unlatches a slim roof-mounted cassette awning (`@PRODUCT_REFERENCE`) and swings its lightweight aluminum arms outward into crisp afternoon shade.

## Creative Objective

Show fast, solo-friendly camp shade deployment in seconds.

## Why This Concept Works

Every camper loves fast camp setup; watching a freestanding awning swing smoothly out sells instant relaxation.

## Visual Hook

Fingertips unzip a slim matte-black aluminum cassette—sweeping a taut canvas awning effortlessly into instant lakeside camp shade.

## Required References

- `@PERSON_REFERENCE`: Overland traveler (`@PERSON_REFERENCE`) wearing a clean olive canvas overshirt and hiking boots.
- `@PRODUCT_REFERENCE`: Slim matte-black aluminum 270-degree cassette awning (`@PRODUCT_REFERENCE`) mounted to the roof rack of a sand-beige overland SUV.
- `@LOCATION_REFERENCE`: Sunlit red-pine forest lakeside turnout (`@LOCATION_REFERENCE`) in crisp afternoon warmth.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Overland traveler (`@PERSON_REFERENCE`) wearing a clean olive canvas overshirt and hiking boots)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit red-pine forest lakeside turnout (`@LOCATION_REFERENCE`) in crisp afternoon warmth)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slim matte-black aluminum 270-degree cassette awning (`@PRODUCT_REFERENCE`) mounted to the roof rack of a sand-beige overland SUV)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` unclips the rear clasp of `@PRODUCT_REFERENCE` and pulls the lead aluminum arm gently outward.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the taut charcoal canvas fans smoothly into place overhead, casting clean cool shade beside the SUV.

## Main Production Prompt

### A. Video Objective
Show fast, solo-friendly camp shade deployment in seconds.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Overland traveler (`@PERSON_REFERENCE`) wearing a clean olive canvas overshirt and hiking boots interacting naturally with Slim matte-black aluminum 270-degree cassette awning (`@PRODUCT_REFERENCE`) mounted to the roof rack of a sand-beige overland SUV.

### D. Environment, Physical Geography & Prop Continuity
Sunlit red-pine forest lakeside turnout (`@LOCATION_REFERENCE`) in crisp afternoon warmth. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens at side-three-quarter SUV angle, 24fps, smooth slight pull-back.

### F. Lighting
Warm afternoon pine forest sunlight (4600K) contrasting cleanly against the newly cast awning shade.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` unclips the rear clasp of `@PRODUCT_REFERENCE` and pulls the lead aluminum arm gently outward.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the taut charcoal canvas fans smoothly into place overhead, casting clean cool shade beside the SUV.

### H. Audio
Crisp aluminum clasp click, smooth taut canvas unfurl rustle, and gentle lakeside pine breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid sagging flapping torn fabric, crooked awning arms, extra SUV doors, or distorted hands.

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
- **Duration:** 15 seconds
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
