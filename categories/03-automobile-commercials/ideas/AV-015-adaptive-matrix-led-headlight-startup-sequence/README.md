# AV-015: The Adaptive Matrix LED Headlight Dusk Ignition Sweep

Category: Automobile and Vehicle Commercials
Subcategory: Automotive Lighting & Tech
Concept ID: AV-015
Target Audience: Automotive tech buyers and industrial lighting enthusiasts aged 22–50
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a quiet blue-hour concrete pavilion (`@LOCATION_REFERENCE`), the sculpted crystal headlamp cluster (`@PRODUCT_REFERENCE`) of a flagship SUV executes a smooth sequential startup sweep across wet pavement.

## Creative Objective

Showcase jewel-like optical precision and signature night-time brand presence.

## Why This Concept Works

Sequential Matrix LED welcome animations have become an iconic visual signature of modern flagship cars.

## Visual Hook

Extreme macro of crystal-clear Matrix LED projectors waking up sequentially in crisp cool-white precision.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted sapphire-clear headlamp housing (`@PRODUCT_REFERENCE`) of a modern pearl-silver flagship SUV with crisp multi-element crystal Matrix LED projectors.
- `@LOCATION_REFERENCE`: Dark architectural concrete parking pavilion at blue-hour dusk (`@LOCATION_REFERENCE`) with faint evening mist.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark architectural concrete parking pavilion at blue-hour dusk (`@LOCATION_REFERENCE`) with faint evening mist)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted sapphire-clear headlamp housing (`@PRODUCT_REFERENCE`) of a modern pearl-silver flagship SUV with crisp multi-element crystal Matrix LED projectors)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of the darkened crystal projector housing of `@PRODUCT_REFERENCE` as an outer daytime light-blade illuminates smoothly inward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the inner quad Matrix LED projectors ignite cleanly in crisp sequence, casting sharp daylight beam lines across the pavilion floor.

## Main Production Prompt

### A. Video Objective
Showcase jewel-like optical precision and signature night-time brand presence.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted sapphire-clear headlamp housing (`@PRODUCT_REFERENCE`) of a modern pearl-silver flagship SUV with crisp multi-element crystal Matrix LED projectors.

### D. Environment, Physical Geography & Prop Continuity
Dark architectural concrete parking pavilion at blue-hour dusk (`@LOCATION_REFERENCE`) with faint evening mist. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime sweeping smoothly from grille edge across the crystal housing, 24fps.

### F. Lighting
Deep cool blue-hour pavilion ambient (6600K) pierced cleanly by crisp 5500K crystal LED elements.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of the darkened crystal projector housing of `@PRODUCT_REFERENCE` as an outer daytime light-blade illuminates smoothly inward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the inner quad Matrix LED projectors ignite cleanly in crisp sequence, casting sharp daylight beam lines across the pavilion floor.

### H. Audio
Clean subtle solid-state relay click, soft futuristic welcome tone, and quiet concrete pavilion ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh lens flare washout, melted plastic housing, flickering erratic strobing, or garbled badge text.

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
