# AV-047: The Zero-Emission Sedan Pure Water-Drop Tailpipe

Category: Automobile and Vehicle Commercials
Subcategory: Clean Mobility & Future Tech
Concept ID: AV-047
Target Audience: Eco-innovators, clean-tech buyers, and engineering viewers aged 24–55
Recommended Platform: YouTube Shorts / LinkedIn Video / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Idling silently over a sunlit botanical courtyard (`@LOCATION_REFERENCE`), a pearl-white hydrogen fuel-cell sedan (`@PRODUCT_REFERENCE`) drips one crystal-clear drop of pure water cleanly from its brushed-aluminum diffuser outlet onto green moss.

## Creative Objective

Communicate zero-carbon tailpipe purity with an unforgettable single-frame visual metaphor.

## Why This Concept Works

One crystal-clear water droplet hitting green moss replaces pages of emissions data.

## Visual Hook

Extreme macro of a futuristic clean-tech sedan's rear diffuser—releasing one crystal-clear drop of pure water instead of smoke.

## Required References

- `@PRODUCT_REFERENCE`: Sleek pearl-white hydrogen fuel-cell flagship sedan rear diffuser (`@PRODUCT_REFERENCE`) with single clean brushed-aluminum water-outlet port.
- `@LOCATION_REFERENCE`: Clean sunlit botanical concrete courtyard (`@LOCATION_REFERENCE`) with fresh green moss and calm morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean sunlit botanical concrete courtyard (`@LOCATION_REFERENCE`) with fresh green moss and calm morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek pearl-white hydrogen fuel-cell flagship sedan rear diffuser (`@PRODUCT_REFERENCE`) with single clean brushed-aluminum water-outlet port)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Extreme 85mm macro of the clean brushed-aluminum outlet beneath `@PRODUCT_REFERENCE` as a single crystal-clear water droplet forms smoothly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the crystal droplet detaches cleanly and lands softly onto sunlit green moss below with zero soot or smoke.

## Main Production Prompt

### A. Video Objective
Communicate zero-carbon tailpipe purity with an unforgettable single-frame visual metaphor.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sleek pearl-white hydrogen fuel-cell flagship sedan rear diffuser (`@PRODUCT_REFERENCE`) with single clean brushed-aluminum water-outlet port.

### D. Environment, Physical Geography & Prop Continuity
Clean sunlit botanical concrete courtyard (`@LOCATION_REFERENCE`) with fresh green moss and calm morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked low behind the rear diffuser, 24fps, crisp water-droplet focus.

### F. Lighting
Fresh morning garden sunlight (5200K) backlighting the crystal water droplet cleanly.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Extreme 85mm macro of the clean brushed-aluminum outlet beneath `@PRODUCT_REFERENCE` as a single crystal-clear water droplet forms smoothly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the crystal droplet detaches cleanly and lands softly onto sunlit green moss below with zero soot or smoke.

### H. Audio
Crisp single clear water drop plink onto damp moss and peaceful morning garden birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid black exhaust smoke, rusty dirty tailpipes, garbled rear bumper logos, or unnatural water flood.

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
