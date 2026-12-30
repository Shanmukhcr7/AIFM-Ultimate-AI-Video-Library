# FC-081: The Ultralight Matte-Sage Down Gilet Morning Zip

Category: Fashion and Clothing Advertisements
Subcategory: Gorpcore & Transitional Layering
Concept ID: FC-081
Target Audience: Urban commuters and trail travelers aged 22–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly along a misty autumn boardwalk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls the zipper of a matte-sage packable down gilet (`@PRODUCT_REFERENCE`) smoothly upward over an oatmeal merino knit.

## Creative Objective

Showcase versatile mid-season core layering without arm restriction.

## Why This Concept Works

Matte sage over oatmeal merino delivers clean gorpcore-meets-minimalism color harmony.

## Visual Hook

Fingertips zip an ultralight matte-sage micro-baffle vest smoothly over oatmeal merino—core warmth with zero sleeve bulk.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) wearing a clean oatmeal merino sweater.
- `@PRODUCT_REFERENCE`: Ultralight matte-sage micro-baffle packable goose-down gilet vest (`@PRODUCT_REFERENCE`) with matte-black reverse-coil chest zipper.
- `@LOCATION_REFERENCE`: Misty autumn lakeside wooden boardwalk (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) wearing a clean oatmeal merino sweater)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty autumn lakeside wooden boardwalk (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultralight matte-sage micro-baffle packable goose-down gilet vest (`@PRODUCT_REFERENCE`) with matte-black reverse-coil chest zipper)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks calmly forward wearing `@PRODUCT_REFERENCE` open over oatmeal merino.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` zips `@PRODUCT_REFERENCE` smoothly upward to the collar and slips hands into side zip pockets.

## Main Production Prompt

### A. Video Objective
Showcase versatile mid-season core layering without arm restriction.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) wearing a clean oatmeal merino sweater wearing/styling Ultralight matte-sage micro-baffle packable goose-down gilet vest (`@PRODUCT_REFERENCE`) with matte-black reverse-coil chest zipper.

### D. Environment, Physical Geography & Prop Continuity
Misty autumn lakeside wooden boardwalk (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking backward smoothly along the boardwalk, 24fps.

### F. Lighting
Soft misty morning sunlight (5200K) grazing matte-sage nylon baffles and oatmeal wool.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks calmly forward wearing `@PRODUCT_REFERENCE` open over oatmeal merino.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` zips `@PRODUCT_REFERENCE` smoothly upward to the collar and slips hands into side zip pockets.

### H. Audio
Crisp reverse-coil zipper glide, soft wooden boardwalk footsteps, and peaceful morning lake breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny puffy plastic vest, extra armholes, crooked zipper, or distorted hands.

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

- **Formula:** `[CHARACTER/GARMENT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking garment drape, weave texture, and talent likeness before video generation prevents fabric morphing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Gimbal tracking or smooth motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/garment and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal lookbook variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form editorial fashion & luxury apparel commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
