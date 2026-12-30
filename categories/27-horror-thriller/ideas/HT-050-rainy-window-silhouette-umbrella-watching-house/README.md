# HT-050: Midnight Streetlamp Black Umbrella Motionless Watcher

Category: Horror and Thriller
Subcategory: Stalker Thriller
Concept ID: HT-050
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Thriller & mystery cinema viewers
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver clean, grounded Hitchcockian Rear-Window stalker tension.

## Visual Hook

Parting living-room blinds at 2 AM to see one motionless black umbrella standing straight beneath the streetlamp staring up.

## Creative Objective

Teach blind-parting rack focus straight down onto motionless streetlamp silhouette.

## Why This Concept Works

Someone standing motionless under a streetlamp staring at your window chills everyone.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A nervous homeowner parting Venetian blinds slightly peering down onto wet midnight street.
- `@PRODUCT_REFERENCE` (required): Venetian window blinds and lone motionless black umbrella standing directly beneath distant streetlamp.
- `@LOCATION_REFERENCE` (required): Dark upstairs apartment window overlooking quiet rainy suburban street at 2 AM.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A nervous homeowner parting Venetian blinds slightly peering down onto wet midnight street.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark upstairs apartment window overlooking quiet rainy suburban street at 2 AM.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Venetian window blinds and lone motionless black umbrella standing directly beneath distant streetlamp.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
Trembling fingers part horizontal window blinds slightly looking down onto rain-slicked midnight curb.

Scene 2 (5–10s):
Duration: 5 seconds.
Solitary figure beneath black umbrella stands dead-still under amber streetlamp tilted directly up at window.

## Main Production Prompt

### A. Video Objective
Teach blind-parting rack focus straight down onto motionless streetlamp silhouette.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A nervous homeowner parting Venetian blinds slightly peering down onto wet midnight street.. Venetian window blinds and lone motionless black umbrella standing directly beneath distant streetlamp..

### D. Environment, Physical Geography & Prop Continuity
Dark upstairs apartment window overlooking quiet rainy suburban street at 2 AM.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 50mm push-in between horizontal blinds racking focus onto distant streetlamp watcher.

### F. Lighting
Dark bedroom interior contrasted with wet amber streetlamp cone illuminating lone black umbrella.

### G. Motion, Physics & Action Timing
Trembling fingers part horizontal window blinds slightly looking down onto rain-slicked midnight curb. Solitary figure beneath black umbrella stands dead-still under amber streetlamp tilted directly up at window.

### H. Audio
Soft Venetian blind clack, steady pouring street rain, tense quiet heart-thump bass.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
supernatural glowing eyes monster, distorted blinds, extra fingers, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 5s / 5s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by Rear Window / minimalist stalker-thriller shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
