# AV-042: The Smoked-Crystal OLED Taillight Evening Welcome

Category: Automobile and Vehicle Commercials
Subcategory: Automotive Lighting & Design
Concept ID: AV-042
Target Audience: Modern crossover buyers and automotive design fans aged 24–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Sitting quietly in a dark-slate home carport at twilight (`@LOCATION_REFERENCE`), a dark-emerald compact SUV (`@PRODUCT_REFERENCE`) awakens its 3D smoked-crystal OLED taillight blades in a crisp outward ruby light ripple.

## Creative Objective

Highlight jewel-like 3D OLED taillight depth and evening curb appeal.

## Why This Concept Works

3D floating OLED blades illuminating sequentially in blue hour create unmistakable visual luxury.

## Visual Hook

Three-dimensional smoked-crystal ruby OLED blades ripple awake sequentially inside a dark twilight carport.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted dark-emerald compact luxury SUV rear quarter (`@PRODUCT_REFERENCE`) featuring three-dimensional smoked-crystal OLED taillight blades.
- `@LOCATION_REFERENCE`: Moody architectural dark-slate home carport at blue-hour twilight (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody architectural dark-slate home carport at blue-hour twilight (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted dark-emerald compact luxury SUV rear quarter (`@PRODUCT_REFERENCE`) featuring three-dimensional smoked-crystal OLED taillight blades)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm profile of the darkened smoked-crystal rear lamp housing on `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, individual 3D ruby OLED fins illuminate smoothly from inner tailgate outward into a crisp uniform signature.

## Main Production Prompt

### A. Video Objective
Highlight jewel-like 3D OLED taillight depth and evening curb appeal.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted dark-emerald compact luxury SUV rear quarter (`@PRODUCT_REFERENCE`) featuring three-dimensional smoked-crystal OLED taillight blades.

### D. Environment, Physical Geography & Prop Continuity
Moody architectural dark-slate home carport at blue-hour twilight (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime gliding smoothly across the rear quarter panel, 24fps.

### F. Lighting
Cool blue-hour twilight ambient (6500K) contrasting with rich deep ruby-red 3D OLED blades.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm profile of the darkened smoked-crystal rear lamp housing on `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, individual 3D ruby OLED fins illuminate smoothly from inner tailgate outward into a crisp uniform signature.

### H. Audio
Subtle electronic welcome relay chime and quiet twilight neighborhood stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flickering blown-out red glare, melted taillight plastic, garbled model badges, or extra lamps.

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
