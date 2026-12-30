# AV-022: The Matte-Yellow Track Coupe Pit-Exit Acceleration

Category: Automobile and Vehicle Commercials
Subcategory: Motorsport & Performance
Concept ID: AV-022
Target Audience: Track-day drivers and performance car enthusiasts aged 18–45
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Poised at the painted exit line of a sunlit racetrack pit lane (`@LOCATION_REFERENCE`), a matte-ochre track coupe (`@PRODUCT_REFERENCE`) squats slightly on its rear suspension and accelerates crisply onto the main straight.

## Creative Objective

Capture visceral mechanical squat, rear-tire grip, and authentic track acceleration.

## Why This Concept Works

Watching real rear suspension squat on painted pit-exit curbs conveys horsepower without fake CGI speed blur.

## Visual Hook

Low rear-three-quarter lens locked inches off pit-exit asphalt as a wide-stance track coupe squats cleanly and rockets forward.

## Required References

- `@PRODUCT_REFERENCE`: Wide-stance matte-ochre-yellow track-focused sports coupe (`@PRODUCT_REFERENCE`) with satin-black front splitter, forged center-lock wheels, and rear carbon wing.
- `@LOCATION_REFERENCE`: Sunlit asphalt racetrack pit-lane exit apron (`@LOCATION_REFERENCE`) lined with red-and-white painted apex curbs.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit asphalt racetrack pit-lane exit apron (`@LOCATION_REFERENCE`) lined with red-and-white painted apex curbs)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wide-stance matte-ochre-yellow track-focused sports coupe (`@PRODUCT_REFERENCE`) with satin-black front splitter, forged center-lock wheels, and rear carbon wing)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low asphalt-level 50mm shot of `@PRODUCT_REFERENCE` idling poised at the pit-exit line with subtle engine vibration.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the rear suspension squats firmly as `@PRODUCT_REFERENCE` launches briskly forward onto the open track straight.

## Main Production Prompt

### A. Video Objective
Capture visceral mechanical squat, rear-tire grip, and authentic track acceleration.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Wide-stance matte-ochre-yellow track-focused sports coupe (`@PRODUCT_REFERENCE`) with satin-black front splitter, forged center-lock wheels, and rear carbon wing.

### D. Environment, Physical Geography & Prop Continuity
Sunlit asphalt racetrack pit-lane exit apron (`@LOCATION_REFERENCE`) lined with red-and-white painted apex curbs. Fixed spatial positions throughout.

### E. Cinematography
50mm low asphalt-level tripod pan tracking the rear quarter acceleration, 24fps.

### F. Lighting
Warm crisp late-afternoon track sun (4400K) grazing red-white apex curbs and matte ochre paint.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low asphalt-level 50mm shot of `@PRODUCT_REFERENCE` idling poised at the pit-exit line with subtle engine vibration.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the rear suspension squats firmly as `@PRODUCT_REFERENCE` launches briskly forward onto the open track straight.

### H. Audio
Crisp mechanical clutch bite, rising high-revving flat-plane exhaust howl echoing off pit wall, and tire chirp. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant billowing burnout smoke clouds, warped spinning rims, garbled curb numbers, or floating chassis.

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
