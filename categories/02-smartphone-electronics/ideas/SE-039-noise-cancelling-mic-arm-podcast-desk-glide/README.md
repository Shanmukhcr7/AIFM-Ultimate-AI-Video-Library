# SE-039: The Low-Profile Studio Boom Arm & Dynamic Mic Glide

Category: Smartphone and Electronics Advertisements
Subcategory: Creator Audio & Podcasting
Concept ID: SE-039
Target Audience: Podcasters, streamers, and voiceover artists aged 20–48
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Seated at a warm-lit podcast desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` reaches gently with one hand to glide a low-profile boom arm and broadcast mic (`@PRODUCT_REFERENCE`) silently into position below their chin.

## Creative Objective

Showcase silent internal-spring articulation and camera-friendly low-profile framing.

## Why This Concept Works

Creators hate squeaky exposed-spring arms blocking their face; silent hydraulic glide solves both pains visually.

## Visual Hook

One-finger push swings a hydraulic low-profile boom arm silently into speaking position right below chin level.

## Required References

- `@PERSON_REFERENCE`: Podcast host (`@PERSON_REFERENCE`) wearing a clean charcoal henley shirt seated at a studio desk.
- `@PRODUCT_REFERENCE`: Low-profile matte-black hydraulic boom arm (`@PRODUCT_REFERENCE`) holding a cylindrical dynamic broadcast microphone with foam windscreen.
- `@LOCATION_REFERENCE`: Warm acoustic-paneled home podcast studio (`@LOCATION_REFERENCE`) with soft amber practical desk lamp behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Podcast host (`@PERSON_REFERENCE`) wearing a clean charcoal henley shirt seated at a studio desk)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm acoustic-paneled home podcast studio (`@LOCATION_REFERENCE`) with soft amber practical desk lamp behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Low-profile matte-black hydraulic boom arm (`@PRODUCT_REFERENCE`) holding a cylindrical dynamic broadcast microphone with foam windscreen)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium close-up as `@PERSON_REFERENCE` reaches calmly toward `@PRODUCT_REFERENCE` tucked low beside the walnut desk edge.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the low-profile boom arm smoothly into place below chin-left where it holds steady with zero bounce.

## Main Production Prompt

### A. Video Objective
Showcase silent internal-spring articulation and camera-friendly low-profile framing.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Podcast host (`@PERSON_REFERENCE`) wearing a clean charcoal henley shirt seated at a studio desk interacting naturally with Low-profile matte-black hydraulic boom arm (`@PRODUCT_REFERENCE`) holding a cylindrical dynamic broadcast microphone with foam windscreen.

### D. Environment, Physical Geography & Prop Continuity
Warm acoustic-paneled home podcast studio (`@LOCATION_REFERENCE`) with soft amber practical desk lamp behind. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at desk eye-level, 24fps, smooth subtle push-in.

### F. Lighting
Warm 3400K soft key + amber acoustic-wall practical glow + crisp cool edge light on matte-black mic.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium close-up as `@PERSON_REFERENCE` reaches calmly toward `@PRODUCT_REFERENCE` tucked low beside the walnut desk edge.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides the low-profile boom arm smoothly into place below chin-left where it holds steady with zero bounce.

### H. Audio
Near-silent fluid mechanical glide, subtle studio desk room tone, and zero spring squeaks. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid sagging mic arm, mic blocking eyes, extra microphone heads, or shifting acoustic panels.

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
- **Duration:** 15 seconds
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
