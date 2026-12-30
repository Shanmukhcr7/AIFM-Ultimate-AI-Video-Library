# AV-049: The Matte-White Sidewalk Delivery Rover Curb Ramp

Category: Automobile and Vehicle Commercials
Subcategory: Robotics & Last-Mile Mobility
Concept ID: AV-049
Target Audience: Tech enthusiasts, urban shoppers, and robotics viewers aged 20–48
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Navigating a sunlit neighborhood brick sidewalk (`@LOCATION_REFERENCE`), a compact six-wheel matte-white delivery rover (`@PRODUCT_REFERENCE`) articulates smoothly up a curb ramp and slows gently with a soft amber courtesy pulse.

## Creative Objective

Showcase polite, pedestrian-friendly last-mile autonomous wheel articulation.

## Why This Concept Works

Friendly proportions and polite crosswalk pauses make urban robotics charming rather than intrusive.

## Visual Hook

Six articulated rocker-bogie wheels climb a neighborhood brick curb ramp smoothly as a compact delivery rover pauses politely at a crosswalk.

## Required References

- `@PRODUCT_REFERENCE`: Compact six-wheel articulated matte-white autonomous sidewalk delivery rover (`@PRODUCT_REFERENCE`) with soft amber courtesy lightstrip and clean hinged cargo lid.
- `@LOCATION_REFERENCE`: Sunlit modern neighborhood brick sidewalk curb ramp (`@LOCATION_REFERENCE`) lined with café patios.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit modern neighborhood brick sidewalk curb ramp (`@LOCATION_REFERENCE`) lined with café patios)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact six-wheel articulated matte-white autonomous sidewalk delivery rover (`@PRODUCT_REFERENCE`) with soft amber courtesy lightstrip and clean hinged cargo lid)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm tracking shot as `@PRODUCT_REFERENCE` approaches the brick curb ramp with all six small articulated wheels conforming smoothly to the slope.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` levels cleanly onto the flat sidewalk and decelerates smoothly with a gentle amber front lightbar pulse.

## Main Production Prompt

### A. Video Objective
Showcase polite, pedestrian-friendly last-mile autonomous wheel articulation.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Compact six-wheel articulated matte-white autonomous sidewalk delivery rover (`@PRODUCT_REFERENCE`) with soft amber courtesy lightstrip and clean hinged cargo lid.

### D. Environment, Physical Geography & Prop Continuity
Sunlit modern neighborhood brick sidewalk curb ramp (`@LOCATION_REFERENCE`) lined with café patios. Fixed spatial positions throughout.

### E. Cinematography
50mm low sidewalk-level tracking slider, 24fps, crisp articulated wheel focus.

### F. Lighting
Bright pleasant morning street sunlight (5100K) casting soft tree shadows over red brick pavers.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm tracking shot as `@PRODUCT_REFERENCE` approaches the brick curb ramp with all six small articulated wheels conforming smoothly to the slope.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` levels cleanly onto the flat sidewalk and decelerates smoothly with a gentle amber front lightbar pulse.

### H. Audio
Soft rubber tread hum on brick pavers, quiet electric servo whisper, and cheerful morning street ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid falling tipped rover, creepy glowing red sci-fi eyes, garbled cargo lid logos, or extra wheels.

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
