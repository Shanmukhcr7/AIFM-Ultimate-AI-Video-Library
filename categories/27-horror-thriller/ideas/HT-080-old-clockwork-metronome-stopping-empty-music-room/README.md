# HT-080: Empty Conservatory Wooden Metronome Ticking Fast

Category: Horror and Thriller
Subcategory: Psychological Tension
Concept ID: HT-080
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Whiplash / thriller cinema learners
Recommended Platform: Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Create clean escalating suspense purely through accelerating visual tempo.

## Visual Hook

Mahogany metronome ticking steadily faster in an empty rehearsal room building pure psychological pressure.

## Creative Objective

Teach crisp rhythmic mahogany pendulum oscillation speeding subtly up.

## Why This Concept Works

Accelerating metronomes wire directly into viewer heart-rate escalation.

## Required References

- `@PRODUCT_REFERENCE` (required): Classic mahogany pyramid metronome swinging fiercely back and forth.
- `@LOCATION_REFERENCE` (required): Dim shadowed rehearsal studio piano top.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dim shadowed rehearsal studio piano top.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic mahogany pyramid metronome swinging fiercely back and forth.)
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
Mahogany pyramid metronome ticks steadily across polished ebony piano lid.

Scene 2 (4–8s):
Duration: 4 seconds.
Camera tightens rapidly as brass weight seems to swing sharper, louder, and faster in intense silence.

## Main Production Prompt

### A. Video Objective
Teach crisp rhythmic mahogany pendulum oscillation speeding subtly up.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Classic mahogany pyramid metronome swinging fiercely back and forth..

### D. Environment, Physical Geography & Prop Continuity
Dim shadowed rehearsal studio piano top.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 85mm push-in locking dead-center on swinging steel metronome needle.

### F. Lighting
Dramatic single warm overhead rehearsal lamp carving mahogany pyramid out of black.

### G. Motion, Physics & Action Timing
Mahogany pyramid metronome ticks steadily across polished ebony piano lid. Camera tightens rapidly as brass weight seems to swing sharper, louder, and faster in intense silence.

### H. Audio
Crisp wood-block metronome *TOCK-TOCK-TOCK* subtly intensifying in reverb and tension.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
exploding broken metronome, distorted wood, flickering light, watermark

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

- Inspired by Inspired by Whiplash / psychological tempo thriller studies (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
