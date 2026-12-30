# AV-097: The Twin-Clutch Sport Coupe Concrete Canyon Pass

Category: Automobile and Vehicle Commercials
Subcategory: Performance & Driver Engagement
Concept ID: AV-097
Target Audience: Sports-car buyers and automotive audio enthusiasts aged 18–45
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Carving through a narrow sunlit limestone mountain gorge (`@LOCATION_REFERENCE`), a matte-chalk-grey sports coupe (`@PRODUCT_REFERENCE`) flashes past camera and executes two razor-sharp twin-clutch downshifts into the next bend.

## Creative Objective

Showcase raw acoustic gorge echo and crisp chassis composure.

## Why This Concept Works

Fixed roadside pass-by shots against vertical stone walls deliver maximum acoustic and speed contrast.

## Visual Hook

Low stationary gorge-wall mic position—a chalk-grey sports coupe flashes past and snaps two crisp twin-clutch downshifts off sheer rock.

## Required References

- `@PRODUCT_REFERENCE`: Sleek matte-chalk-grey rear-drive sports coupe (`@PRODUCT_REFERENCE`) with satin-black rear diffuser and twin center-exit titanium exhausts.
- `@LOCATION_REFERENCE`: Narrow sunlit vertical limestone mountain gorge road (`@LOCATION_REFERENCE`) echoing sharply off sheer rock walls.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Narrow sunlit vertical limestone mountain gorge road (`@LOCATION_REFERENCE`) echoing sharply off sheer rock walls)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-chalk-grey rear-drive sports coupe (`@PRODUCT_REFERENCE`) with satin-black rear diffuser and twin center-exit titanium exhausts)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Fixed roadside 50mm view looking up the empty sunlit limestone gorge road as distant engine howl builds rapidly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` flashes cleanly past camera and brakes sharply with two crisp downshift pops into the canyon bend.

## Main Production Prompt

### A. Video Objective
Showcase raw acoustic gorge echo and crisp chassis composure.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sleek matte-chalk-grey rear-drive sports coupe (`@PRODUCT_REFERENCE`) with satin-black rear diffuser and twin center-exit titanium exhausts.

### D. Environment, Physical Geography & Prop Continuity
Narrow sunlit vertical limestone mountain gorge road (`@LOCATION_REFERENCE`) echoing sharply off sheer rock walls. Fixed spatial positions throughout.

### E. Cinematography
50mm roadside tripod pan snapping cleanly as the coupe flashes past toward the gorge curve, 24fps.

### F. Lighting
Crisp afternoon sunlight (4800K) slicing down between tall pale limestone gorge walls.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Fixed roadside 50mm view looking up the empty sunlit limestone gorge road as distant engine howl builds rapidly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` flashes cleanly past camera and brakes sharply with two crisp downshift pops into the canyon bend.

### H. Audio
Rising Doppler sport-coupe approach howl, two razor-crisp twin-clutch downshift exhaust barks echoing off limestone walls. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant fake flame explosions, warped wheels, garbled plates, or blurry smeared car body.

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
