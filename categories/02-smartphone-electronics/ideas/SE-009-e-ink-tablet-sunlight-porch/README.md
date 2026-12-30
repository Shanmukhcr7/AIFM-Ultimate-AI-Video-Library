# SE-009: The Matte E-Ink Reading Tablet Sunlight-Porch Clarity

Category: Smartphone and Electronics Advertisements
Subcategory: Tablets & E-Readers
Concept ID: SE-009
Target Audience: Avid readers, students, and glare-sensitive professionals aged 22–60
Recommended Platform: Instagram Reels / Pinterest Watch / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Resting on a sunlit outdoor teak patio table beside a stationary ceramic coffee cup (`@LOCATION_REFERENCE`), an ultra-thin slate-framed matte E-Ink reading tablet (`@PRODUCT_REFERENCE`, showing clean minimalist geometric chapter lines instead of dense readable paragraphs) displays zero glare under direct golden sunlight.

## Creative Objective

Prove paper-like anti-glare sunlight readability compared to glossy glass tablets.

## Why This Concept Works

Every reader has squinted at a glossy tablet screen outdoors. Direct sunlight hitting a completely glare-free matte surface proves the benefit visually.

## Visual Hook

Warm outdoor sunlight sweeps directly across the paper-matte screen with zero mirror glare.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-thin slate-framed matte E-Ink reading tablet with paper-textured off-white display.
- `@LOCATION_REFERENCE`: Sunlit teak patio table with a stationary cream ceramic coffee cup at upper-left and calm sunlit greenery bokeh.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit teak patio table with a stationary cream ceramic coffee cup at upper-left and calm sunlit greenery bokeh)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-thin slate-framed matte E-Ink reading tablet with paper-textured off-white display)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low-angle 50mm slider pass across the ultra-thin 4.7mm aluminum side profile and completely glare-free matte screen.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle rise to a clean overhead-diagonal composition beside the stationary coffee cup.

## Main Production Prompt

### A. Video Objective
Prove paper-like anti-glare sunlight readability compared to glossy glass tablets.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-thin slate-framed matte E-Ink reading tablet with paper-textured off-white display.

### D. Environment, Physical Geography & Prop Continuity
Sunlit teak patio table with a stationary cream ceramic coffee cup at upper-left and calm sunlit greenery bokeh. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on a motorized slider, 24fps.

### F. Lighting
Direct warm morning outdoor sunlight from camera-left revealing zero screen reflection.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low-angle 50mm slider pass across the ultra-thin 4.7mm aluminum side profile and completely glare-free matte screen.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle rise to a clean overhead-diagonal composition beside the stationary coffee cup.

### H. Audio
Peaceful morning patio ambience. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid glossy mirror reflections on the E-Ink screen, garbled dense paragraphs of text, or shifting coffee cup.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
