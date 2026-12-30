# MH-040: Highland Bagpiper Lone Silhouette Above Misty Glen

Category: Mythology and Historical Cinematics
Subcategory: Scottish Historical Heritage
Concept ID: MH-040
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: History, Outlander & travel cinema fans
Recommended Platform: Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver unmistakable Scottish Highland historical atmosphere.

## Visual Hook

Lone tartan silhouette atop a misty granite crag sending haunting bagpipe drone notes rolling across the loch.

## Creative Objective

Teach misty loch depth and proud steady piper posture in highland breeze.

## Why This Concept Works

Highland pipers in valley mist create instant emotional chills.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A weathered Scottish Highlander in dark tartan wool plaid standing steady atop mossy crag playing wooden bagpipes.
- `@PRODUCT_REFERENCE` (required): Tartan-covered Great Highland bagpipes with tall carved drones.
- `@LOCATION_REFERENCE` (required): Dramatic misty emerald Scottish valley loch at moody golden break of dawn.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A weathered Scottish Highlander in dark tartan wool plaid standing steady atop mossy crag playing wooden bagpipes.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dramatic misty emerald Scottish valley loch at moody golden break of dawn.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tartan-covered Great Highland bagpipes with tall carved drones.)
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
Highlander stands proudly on mossy boulder crag inflating tartan bagpipe drones steadily.

Scene 2 (7–15s):
Duration: 8 seconds.
Drone orbits wide revealing sweeping misty emerald valley and silver loch stretching far below.

## Main Production Prompt

### A. Video Objective
Teach misty loch depth and proud steady piper posture in highland breeze.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A weathered Scottish Highlander in dark tartan wool plaid standing steady atop mossy crag playing wooden bagpipes.. Tartan-covered Great Highland bagpipes with tall carved drones..

### D. Environment, Physical Geography & Prop Continuity
Dramatic misty emerald Scottish valley loch at moody golden break of dawn.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 35mm aerial drone orbit circling piper silhouette high above misty loch valley.

### F. Lighting
Cool moody highland dawn pierced by warm golden sunbreak across distant loch water.

### G. Motion, Physics & Action Timing
Highlander stands proudly on mossy boulder crag inflating tartan bagpipe drones steadily. Drone orbits wide revealing sweeping misty emerald valley and silver loch stretching far below.

### H. Audio
Rich resonant solo Highland bagpipe melody echoing long across misty mountain valley.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
bright neon synthetic costume, distorted bagpipe tubes, extra fingers, watermark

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

- Inspired by Inspired by Scottish Highland cinema reels on Vimeo & Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
