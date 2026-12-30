# AV-005: The Brushed-Aluminum Electric Cafe Racer Dawn Alley

Category: Automobile and Vehicle Commercials
Subcategory: Motorcycles & Two-Wheelers
Concept ID: AV-005
Target Audience: Urban riders, industrial design fans, and moto commuters aged 22–45
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked in a damp brick warehouse alley at dawn (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` swings onto a brushed-aluminum electric cafe racer (`@PRODUCT_REFERENCE`), illuminates the circular halo headlamp, and glides silently into morning mist.

## Creative Objective

Blend classic cafe-racer silhouette with whisper-quiet instant electric torque.

## Why This Concept Works

Contrast between vintage leather/brick alley texture and silent halo-lit electric glide creates immediate intrigue.

## Visual Hook

A gloved hand flicks up a machined kickstand and rolls silently past rising dawn alley steam with zero exhaust noise.

## Required References

- `@PERSON_REFERENCE`: Rider (`@PERSON_REFERENCE`) wearing a matte-black open-face helmet with tinted visor, brown leather moto jacket, and riding gloves.
- `@PRODUCT_REFERENCE`: Sculpted brushed-aluminum & matte-black electric cafe racer motorcycle (`@PRODUCT_REFERENCE`) with round halo LED headlamp and stitched brown leather solo saddle.
- `@LOCATION_REFERENCE`: Quiet damp brick warehouse alley at crisp blue dawn (`@LOCATION_REFERENCE`) with soft morning steam rising from a grate.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Rider (`@PERSON_REFERENCE`) wearing a matte-black open-face helmet with tinted visor, brown leather moto jacket, and riding gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet damp brick warehouse alley at crisp blue dawn (`@LOCATION_REFERENCE`) with soft morning steam rising from a grate)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted brushed-aluminum & matte-black electric cafe racer motorcycle (`@PRODUCT_REFERENCE`) with round halo LED headlamp and stitched brown leather solo saddle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low 50mm side profile as `@PERSON_REFERENCE` lifts the machined kickstand cleanly and thumbs the starter, illuminating the round halo headlamp of `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` twists the throttle smoothly and glides `@PRODUCT_REFERENCE` silently forward through gentle alley steam.

## Main Production Prompt

### A. Video Objective
Blend classic cafe-racer silhouette with whisper-quiet instant electric torque.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Rider (`@PERSON_REFERENCE`) wearing a matte-black open-face helmet with tinted visor, brown leather moto jacket, and riding gloves interacting naturally with Sculpted brushed-aluminum & matte-black electric cafe racer motorcycle (`@PRODUCT_REFERENCE`) with round halo LED headlamp and stitched brown leather solo saddle.

### D. Environment, Physical Geography & Prop Continuity
Quiet damp brick warehouse alley at crisp blue dawn (`@LOCATION_REFERENCE`) with soft morning steam rising from a grate. Fixed spatial positions throughout.

### E. Cinematography
50mm low-angle gimbal tracking shot at 24fps, smooth alley follow.

### F. Lighting
Cool blue-hour brick alley ambient (6400K) pierced by crisp warm-white halo headlamp and rising mist.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low 50mm side profile as `@PERSON_REFERENCE` lifts the machined kickstand cleanly and thumbs the starter, illuminating the round halo headlamp of `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` twists the throttle smoothly and glides `@PRODUCT_REFERENCE` silently forward through gentle alley steam.

### H. Audio
Crisp metal kickstand snap, subtle high-tech electric belt drive whir, and damp tire roll on brick. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid noisy exhaust pipes appearing, extra wheels, warped spoke rims, or distorted gloved hands.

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

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
