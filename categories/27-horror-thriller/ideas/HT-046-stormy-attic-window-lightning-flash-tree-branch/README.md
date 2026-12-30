# HT-046: Midnight Bedroom Window Lightning Flash Figure Silhouette

Category: Horror and Thriller
Subcategory: Classic Thriller Suspense
Concept ID: HT-046
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Horror & thriller cinema fans
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Execute the classic lightning-flash lawn silhouette reveal cleanly.

## Visual Hook

Three seconds of pitch-black backyard — then blinding white lightning reveals a motionless raincoat silhouette on the lawn.

## Creative Objective

Teach split-second brilliant blue-white lightning flash exposing backyard figure.

## Why This Concept Works

Lightning flashes revealing someone standing silently in the yard never fail.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A tense woman standing quietly inside dark bedroom peering out rain-lashed windowpane.
- `@PRODUCT_REFERENCE` (required): Rain-streaked windowpane overlooking dark storm-whipped backyard trees.
- `@LOCATION_REFERENCE` (required): Dark quiet upstairs bedroom during heavy midnight thunderstorm.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A tense woman standing quietly inside dark bedroom peering out rain-lashed windowpane.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark quiet upstairs bedroom during heavy midnight thunderstorm.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rain-streaked windowpane overlooking dark storm-whipped backyard trees.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
Woman stands cautiously inside dark bedroom watching rain streak glass over pitch-black yard.

Scene 2 (4–8s):
Duration: 4 seconds.
Brilliant white-blue lightning flash illuminates motionless dark raincoat silhouette standing silently staring up from lawn.

## Main Production Prompt

### A. Video Objective
Teach split-second brilliant blue-white lightning flash exposing backyard figure.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A tense woman standing quietly inside dark bedroom peering out rain-lashed windowpane.. Rain-streaked windowpane overlooking dark storm-whipped backyard trees..

### D. Environment, Physical Geography & Prop Continuity
Dark quiet upstairs bedroom during heavy midnight thunderstorm.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Locked 50mm over-shoulder bedroom window shot holding tense focus on dark rainy lawn.

### F. Lighting
Pitch-dark bedroom and yard shattered by one blinding 0.3-second electric blue lightning flash.

### G. Motion, Physics & Action Timing
Woman stands cautiously inside dark bedroom watching rain streak glass over pitch-black yard. Brilliant white-blue lightning flash illuminates motionless dark raincoat silhouette standing silently staring up from lawn.

### H. Audio
Heavy rain on glass, deafening sudden *CRACK-BOOM!* lightning thunderclap, sharp gasped breath.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon monster face pressed on window, distorted tree, extra fingers, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by classic storm-window thriller tropes on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
