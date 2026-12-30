# AV-036: The Deep-Emerald Grand Tourer Viaduct Dusk Sweep

Category: Automobile and Vehicle Commercials
Subcategory: Grand Tourers & Luxury Coupes
Concept ID: AV-036
Target Audience: Luxury GT buyers and automotive cinema fans aged 28–60
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising effortlessly across a high mountain viaduct at twilight (`@LOCATION_REFERENCE`), a long-hood deep-emerald grand tourer (`@PRODUCT_REFERENCE`) cuts cleanly through cool valley air as warm dusk horizon light traces its sculpted shoulder line.

## Creative Objective

Showcase effortless transcontinental grand-touring poise and sculptural proportions.

## Why This Concept Works

Long-hood emerald proportions gliding across an elevated viaduct deliver classic automotive cinema grandeur.

## Visual Hook

Elevated crane-style tracking sweep glides alongside a long-hood emerald grand tourer crossing a misty mountain viaduct at dusk.

## Required References

- `@PRODUCT_REFERENCE`: Long-hood deep-emerald metallic grand touring coupe (`@PRODUCT_REFERENCE`) with satin-silver window surround and multi-spoke diamond-cut wheels.
- `@LOCATION_REFERENCE`: Sweeping concrete mountain valley viaduct bridge at blue-hour dusk (`@LOCATION_REFERENCE`) with warm orange horizon glow behind distant peaks.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sweeping concrete mountain valley viaduct bridge at blue-hour dusk (`@LOCATION_REFERENCE`) with warm orange horizon glow behind distant peaks)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Long-hood deep-emerald metallic grand touring coupe (`@PRODUCT_REFERENCE`) with satin-silver window surround and multi-spoke diamond-cut wheels)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Elevated 50mm side-tracking shot cruising beside `@PRODUCT_REFERENCE` as it glides smoothly past concrete bridge pillars.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera arcs gently ahead of the sculpted long hood as twin cool-white LED headlamps illuminate the curving viaduct ahead.

## Main Production Prompt

### A. Video Objective
Showcase effortless transcontinental grand-touring poise and sculptural proportions.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Long-hood deep-emerald metallic grand touring coupe (`@PRODUCT_REFERENCE`) with satin-silver window surround and multi-spoke diamond-cut wheels.

### D. Environment, Physical Geography & Prop Continuity
Sweeping concrete mountain valley viaduct bridge at blue-hour dusk (`@LOCATION_REFERENCE`) with warm orange horizon glow behind distant peaks. Fixed spatial positions throughout.

### E. Cinematography
50mm elevated chase-arm tracking shot sweeping from side profile to sweeping three-quarter front, 24fps.

### F. Lighting
Cool blue twilight valley mist (6400K) contrasting with warm amber sunset ribbon along distant peaks.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Elevated 50mm side-tracking shot cruising beside `@PRODUCT_REFERENCE` as it glides smoothly past concrete bridge pillars.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera arcs gently ahead of the sculpted long hood as twin cool-white LED headlamps illuminate the curving viaduct ahead.

### H. Audio
Refined muffled twin-turbo V8 cruise hum, clean aerodynamic wind hush, and distant valley stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid warped spinning multi-spoke rims, garbled plates, crooked bridge guardrails, or floating car.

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
