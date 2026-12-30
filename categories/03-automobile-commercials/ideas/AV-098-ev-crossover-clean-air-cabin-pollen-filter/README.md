# AV-098: The Hepa-Filtered EV Cabin Spring Blossom Sanctuary

Category: Automobile and Vehicle Commercials
Subcategory: Health, Comfort & Cabin Tech
Concept ID: AV-098
Target Audience: Families, allergy-sensitive drivers, and modern EV buyers aged 26–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked beneath blooming spring cherry trees (`@LOCATION_REFERENCE`) as pink petals drift gently outside the acoustic glass, `@PERSON_REFERENCE` closes the door of a Nordic-wool EV cabin (`@PRODUCT_REFERENCE`) and relaxes in pure filtered serenity.

## Creative Objective

Visualize hospital-grade HEPA cabin filtration through spring blossom contrast.

## Why This Concept Works

Spring petals swirling outside sealed glass communicate allergy-free cabin sanctuary with zero medical charts.

## Visual Hook

Pink spring blossom petals drift past outside glass while a serene wool-and-ash EV cabin seals into calm filtered air.

## Required References

- `@PERSON_REFERENCE`: Driver (`@PERSON_REFERENCE`) wearing a clean cream linen overshirt taking a relaxed calm breath inside the cabin.
- `@PRODUCT_REFERENCE`: Bright minimalist Nordic-wool & blond-ash EV crossover interior (`@PRODUCT_REFERENCE`) with concealed micro-slotted dash air diffuser and acoustic side glass.
- `@LOCATION_REFERENCE`: Sunlit cherry-blossom-lined park avenue in spring (`@LOCATION_REFERENCE`) with soft pink petals drifting gently across the windshield outside.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver (`@PERSON_REFERENCE`) wearing a clean cream linen overshirt taking a relaxed calm breath inside the cabin)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit cherry-blossom-lined park avenue in spring (`@LOCATION_REFERENCE`) with soft pink petals drifting gently across the windshield outside)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bright minimalist Nordic-wool & blond-ash EV crossover interior (`@PRODUCT_REFERENCE`) with concealed micro-slotted dash air diffuser and acoustic side glass)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm interior shot as soft pink cherry petals drift past the open window before the heavy acoustic glass glides smoothly upward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the window seals shut quietly as `@PERSON_REFERENCE` breathes in calmly inside the serene blond-ash cabin.

## Main Production Prompt

### A. Video Objective
Visualize hospital-grade HEPA cabin filtration through spring blossom contrast.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver (`@PERSON_REFERENCE`) wearing a clean cream linen overshirt taking a relaxed calm breath inside the cabin interacting naturally with Bright minimalist Nordic-wool & blond-ash EV crossover interior (`@PRODUCT_REFERENCE`) with concealed micro-slotted dash air diffuser and acoustic side glass.

### D. Environment, Physical Geography & Prop Continuity
Sunlit cherry-blossom-lined park avenue in spring (`@LOCATION_REFERENCE`) with soft pink petals drifting gently across the windshield outside. Fixed spatial positions throughout.

### E. Cinematography
50mm interior three-quarter cinema lens framing driver, blond-ash dash, and drifting petals outside, 24fps.

### F. Lighting
Soft warm spring sunlight (4900K) filtering cleanly through pale pink blossoms onto blond ash wood.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm interior shot as soft pink cherry petals drift past the open window before the heavy acoustic glass glides smoothly upward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the window seals shut quietly as `@PERSON_REFERENCE` breathes in calmly inside the serene blond-ash cabin.

### H. Audio
Gentle spring breeze outside muting cleanly as acoustic glass seals shut, leaving ultra-soft filtered airflow hush. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid petals clipping inside closed cabin, garbled center screen UI, extra dashboard vents, or distorted face.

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
