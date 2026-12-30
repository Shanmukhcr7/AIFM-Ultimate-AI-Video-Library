# SE-042: The Pocket 360 Action Camera Alpine Powder Orbit

Category: Smartphone and Electronics Advertisements
Subcategory: Action Cameras & 360 Optics
Concept ID: SE-042
Target Audience: Skiers, snowboarders, and action vloggers aged 18–38
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

High on a bright alpine snow ridge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wipes fine frost cleanly off the convex glass lens of a compact 360 camera (`@PRODUCT_REFERENCE`) and raises it smoothly out over sparkling snow.

## Creative Objective

Show cold-weather durability and dual-lens 360 portability for snow sports.

## Why This Concept Works

Wiping real snow crystals off convex glass in crisp sunlight makes rugged outdoor usability feel authentic.

## Visual Hook

Gloved hand wipes fine frost crystals off a convex glass 360 lens before extending the compact pole into bright alpine sun.

## Required References

- `@PERSON_REFERENCE`: Skier (`@PERSON_REFERENCE`) wearing a slate technical shell jacket, ski goggles pushed onto helmet, and insulated gloves.
- `@PRODUCT_REFERENCE`: Vertical candy-bar matte-black 360 action camera (`@PRODUCT_REFERENCE`) with dual convex glass fisheye lenses mounted atop an invisible-style carbon selfie pole.
- `@LOCATION_REFERENCE`: Sunlit crisp alpine snow ridge (`@LOCATION_REFERENCE`) with sparkling powder snow and distant jagged white peaks.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Skier (`@PERSON_REFERENCE`) wearing a slate technical shell jacket, ski goggles pushed onto helmet, and insulated gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit crisp alpine snow ridge (`@LOCATION_REFERENCE`) with sparkling powder snow and distant jagged white peaks)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Vertical candy-bar matte-black 360 action camera (`@PRODUCT_REFERENCE`) with dual convex glass fisheye lenses mounted atop an invisible-style carbon selfie pole)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Close-up 50mm shot as `@PERSON_REFERENCE` brushes fine powder snow gently off the convex front glass of `@PRODUCT_REFERENCE` with a gloved thumb.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` extends the carbon pole smoothly outward as the camera pulls back to frame both athlete and glowing alpine peaks.

## Main Production Prompt

### A. Video Objective
Show cold-weather durability and dual-lens 360 portability for snow sports.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Skier (`@PERSON_REFERENCE`) wearing a slate technical shell jacket, ski goggles pushed onto helmet, and insulated gloves interacting naturally with Vertical candy-bar matte-black 360 action camera (`@PRODUCT_REFERENCE`) with dual convex glass fisheye lenses mounted atop an invisible-style carbon selfie pole.

### D. Environment, Physical Geography & Prop Continuity
Sunlit crisp alpine snow ridge (`@LOCATION_REFERENCE`) with sparkling powder snow and distant jagged white peaks. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at 24fps, crisp bright snow exposure with natural specular glint.

### F. Lighting
Bright crisp alpine sunlight (5800K) + pure snow ground bounce fill.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Close-up 50mm shot as `@PERSON_REFERENCE` brushes fine powder snow gently off the convex front glass of `@PRODUCT_REFERENCE` with a gloved thumb.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` extends the carbon pole smoothly outward as the camera pulls back to frame both athlete and glowing alpine peaks.

### H. Audio
Crisp snow crunch, subtle glove-on-glass brush, and crisp mountain wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid extra lenses, melted camera housing, blown-out pure white snow clipping, or distorted gloved fingers.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
