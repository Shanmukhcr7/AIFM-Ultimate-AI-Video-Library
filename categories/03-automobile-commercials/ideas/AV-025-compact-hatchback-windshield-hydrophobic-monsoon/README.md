# AV-025: The Acoustic Glass & Hydrophobic Wiper Monsoon Sweep

Category: Automobile and Vehicle Commercials
Subcategory: All-Weather Safety & Visibility
Concept ID: AV-025
Target Audience: Everyday family drivers and monsoon commuters aged 24–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

From inside a quiet acoustic-glass cabin (`@LOCATION_REFERENCE`), heavy tropical rain beads across a sleek windshield (`@PRODUCT_REFERENCE`) before a single smooth aero-blade pass clears crystal visibility effortlessly.

## Creative Objective

Show calm rainy-season visibility and quiet acoustic cabin refuge.

## Why This Concept Works

Every monsoon commuter immediately relates to noisy streaky wipers; a silent streak-free clear feels deeply satisfying.

## Visual Hook

Heavy monsoon rain sheets across a windshield—then one silent aerodynamic wiper pass leaves crystal-clear streak-free glass.

## Required References

- `@PRODUCT_REFERENCE`: Sleek pearl-grey compact crossover windshield (`@PRODUCT_REFERENCE`) with concealed aero wiper blades and rain-sensing acoustic glass.
- `@LOCATION_REFERENCE`: Interior POV looking through windshield onto a lush green tropical monsoon tree-lined avenue (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Interior POV looking through windshield onto a lush green tropical monsoon tree-lined avenue (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek pearl-grey compact crossover windshield (`@PRODUCT_REFERENCE`) with concealed aero wiper blades and rain-sensing acoustic glass)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Dashboard 35mm POV looking through beaded raindrops on `@PRODUCT_REFERENCE` as warm distant taillights blur softly behind the wet glass.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the concealed aero wiper arms sweep cleanly upward and back, leaving crystal-clear streak-free visibility.

## Main Production Prompt

### A. Video Objective
Show calm rainy-season visibility and quiet acoustic cabin refuge.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sleek pearl-grey compact crossover windshield (`@PRODUCT_REFERENCE`) with concealed aero wiper blades and rain-sensing acoustic glass.

### D. Environment, Physical Geography & Prop Continuity
Interior POV looking through windshield onto a lush green tropical monsoon tree-lined avenue (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
35mm interior dashboard POV locked steadily forward, 24fps.

### F. Lighting
Cool overcast monsoon daylight (6200K) filtering through lush green street trees and sparkling water beads.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Dashboard 35mm POV looking through beaded raindrops on `@PRODUCT_REFERENCE` as warm distant taillights blur softly behind the wet glass.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the concealed aero wiper arms sweep cleanly upward and back, leaving crystal-clear streak-free visibility.

### H. Audio
Muted heavy rain patter against acoustic laminated glass and whisper-quiet rubber blade glide. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid streaky smeared glass, crooked wiper arms, garbled dashboard screen UI, or extra wipers.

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
