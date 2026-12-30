# HT-006: Abandoned Heritage Haveli Midnight Anklet Echo

Category: Horror and Thriller
Subcategory: South Asian Gothic Horror
Concept ID: HT-006
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video + Image-to-Video
Target Audience: Indian horror & folklore fans
Recommended Platform: Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Blend authentic Indian gothic haveli architecture with classic unseen-footstep suspense.

## Visual Hook

Empty moonlit haveli courtyard echoing suddenly with slow rhythmic silver ghungroo anklet steps.

## Creative Objective

Teach lantern-lit carved sandstone arches and tense freezing stillness.

## Why This Concept Works

Unseen ghungroo steps echoing in empty heritage havelis are iconic Indian horror.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A startled night watchman holding a brass lantern frozen dead-still beneath carved sandstone arches.
- `@PRODUCT_REFERENCE` (required): Swinging warm brass hurricane lantern casting jagged shadows across empty carved jharokha corridor.
- `@LOCATION_REFERENCE` (required): Crumbling centuries-old Rajasthani stone haveli courtyard shrouded in midnight mist.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A startled night watchman holding a brass lantern frozen dead-still beneath carved sandstone arches.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crumbling centuries-old Rajasthani stone haveli courtyard shrouded in midnight mist.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Swinging warm brass hurricane lantern casting jagged shadows across empty carved jharokha corridor.)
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
Night watchman paces quiet crumbling sandstone colonnade swinging brass hurricane lantern.

Scene 2 (7–15s):
Duration: 8 seconds.
Watchman freezes mid-step whipping lantern light toward empty moonlit courtyard stairs as wooden shutter slams.

## Main Production Prompt

### A. Video Objective
Teach lantern-lit carved sandstone arches and tense freezing stillness.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A startled night watchman holding a brass lantern frozen dead-still beneath carved sandstone arches.. Swinging warm brass hurricane lantern casting jagged shadows across empty carved jharokha corridor..

### D. Environment, Physical Geography & Prop Continuity
Crumbling centuries-old Rajasthani stone haveli courtyard shrouded in midnight mist.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 35mm Steadicam glide backing slowly down dark colonnade as watchman swings lantern nervously.

### F. Lighting
Warm flickering brass hurricane lantern against cold silver-blue moonlit courtyard mist.

### G. Motion, Physics & Action Timing
Night watchman paces quiet crumbling sandstone colonnade swinging brass hurricane lantern. Watchman freezes mid-step whipping lantern light toward empty moonlit courtyard stairs as wooden shutter slams.

### H. Audio
Quiet cricket night broken by eerie slow *chan-chan-chan* silver anklet steps echoing closer.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cheesy floating white bedsheet ghost, distorted arches, extra limbs, watermark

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

- Inspired by Inspired by Indian gothic folklore horror shorts on YouTube India (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
