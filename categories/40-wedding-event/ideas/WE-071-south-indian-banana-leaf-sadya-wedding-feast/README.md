# WE-071: Serving Twenty-Four Dish Sadya Feast On Banana Leaf

Category: Wedding and Event Promotions
Subcategory: Reception, Cake & Culinary Showcases
Concept ID: WE-071
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: South Indian wedding caterers, culinary heritage creators, AIFM students
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Rhythmic traditional South Indian wedding feast celebration.

## Visual Hook

Fresh green plantain leaves, twenty colorful dishes, and warm golden payasam poured from brass.

## Creative Objective

Capture vibrant curry colors, crisp papadam, and smooth golden payasam pour.

## Why This Concept Works

Fast rhythmic Sadya-serving reels spark massive regional pride and hunger.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE server in crisp cream mundu ladling golden ghee payasam onto fresh green leaf.
- `@PRODUCT_REFERENCE` (required): Fresh glossy green plantain leaf laden neatly with colorful traditional Sadya curries and papadam.
- `@LOCATION_REFERENCE` (required): Airy sunlit traditional wedding dining hall lined with cheerful guests.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE server in crisp cream mundu ladling golden ghee payasam onto fresh green leaf.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Airy sunlit traditional wedding dining hall lined with cheerful guests.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fresh glossy green plantain leaf laden neatly with colorful traditional Sadya curries and papadam.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–7s):
Duration: 7 seconds.
Servers move briskly ladling vibrant saffron avial, crimson pickle, and crisp rice onto green leaf.

Scene 2 (7–15s):
Duration: 8 seconds.
Gleaming brass pitcher pours warm golden palada payasam smoothly beside crushed papadam.

## Main Production Prompt

### A. Video Objective
Capture vibrant curry colors, crisp papadam, and smooth golden payasam pour.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE server in crisp cream mundu ladling golden ghee payasam onto fresh green leaf.. Fresh glossy green plantain leaf laden neatly with colorful traditional Sadya curries and papadam..

### D. Environment, Physical Geography & Prop Continuity
Airy sunlit traditional wedding dining hall lined with cheerful guests.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm smooth angled glide moving down leaf row as warm brass ladle pours payasam.

### F. Lighting
Bright warm morning dining hall daylight gleaming off glossy green plantain leaves.

### G. Motion, Physics & Action Timing
Servers move briskly ladling vibrant saffron avial, crimson pickle, and crisp rice onto green leaf. Gleaming brass pitcher pours warm golden palada payasam smoothly beside crushed papadam.

### H. Audio
Crisp brass ladle *CLINK*, gentle liquid pour, cheerful wedding hall chatter.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
wilted torn brown leaf, messy spilled slop, extra fingers, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 7s / 8s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

## How to Generate

1. Generate or stage `@LOCATION_REFERENCE` first using [location-sheet.md](prompts/location/location-sheet.md) with zero people or hero clutter.
2. Generate `@PRODUCT_REFERENCE` / talent sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
3. Run [scene-01.md](prompts/scenes/scene-01.md) using Image-to-Video / Reference-to-Video.
4. Export the crisp last frame of Scene 1 as `@PREVIOUS_SCENE_LAST_FRAME` and run [scene-02.md](prompts/scenes/scene-02.md).
5. Always obtain explicit written consent before using any real person's likeness or cloned voice (`@PERSON_REFERENCE` / `@VOICE_REFERENCE`).

## Prompt Engineering Breakdown

- **Reference Separation:** Locking `@LOCATION_REFERENCE` independently from `@PRODUCT_REFERENCE` prevents set geometry from warping when camera movement begins.
- **Last-Frame Chaining:** `@PREVIOUS_SCENE_LAST_FRAME` eliminates jarring exposure jumps between Scene 1 and Scene 2.
- **Raw Audio Discipline:** Explicit foley and ambient room tone prevent synthetic stock-music hallucinations.

## Common Mistakes

- Overcrowding the first prompt with multiple camera moves at once.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` when transitioning to Scene 2, causing lighting or prop drift.
- Leaving negative constraints generic instead of targeting category-specific failure modes.

## Improvement Tips

- If motion feels rushed, trim secondary background action and emphasize 24fps 180-degree shutter smoothness.
- If texture softens on the hero subject, tighten the lens focal length description and anchor with a cleaner keyframe still.

## Research References

- Inspired by Inspired by Kerala & Tamil wedding Sadya feast reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
