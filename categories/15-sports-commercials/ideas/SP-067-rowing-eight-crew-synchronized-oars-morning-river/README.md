# SP-067: The Varsity Eight Rowing Crew Synchronized Catch & Mist

Category: Sports Commercials
Subcategory: Track & Olympic Athletics
Concept ID: SP-067
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Collegiate rowers and heritage sportswear brands aged 16–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a misty golden sunrise river (`@LOCATION_REFERENCE`), an eight-person varsity crew (`@PERSON_REFERENCE`) drops eight painted blades into calm water in perfect unison (`@PRODUCT_REFERENCE`).

## Visual Hook

Eight blades enter mirror-calm dawn river in one razor-sharp unison—launching sixty feet of carbon shell forward.

## Creative Objective

Celebrate ultimate team synchronization and early-morning discipline.

## Why This Concept Works

Eight-oar synchronized blade catches through dawn mist define team synergy.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Eight synchronized rowers (`@PERSON_REFERENCE`) wearing matching navy racing kits leaning forward in crisp unison
- `@PRODUCT_REFERENCE` (required): Long sleek racing eight rowing shell (`@PRODUCT_REFERENCE`) with eight painted oar blades dropping into river glass in one splash
- `@LOCATION_REFERENCE` (required): Misty golden sunrise river course (`@LOCATION_REFERENCE`) bordered by autumn trees
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Eight synchronized rowers (`@PERSON_REFERENCE`) wearing matching navy racing kits leaning forward in crisp unison)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty golden sunrise river course (`@LOCATION_REFERENCE`) bordered by autumn trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Long sleek racing eight rowing shell (`@PRODUCT_REFERENCE`) with eight painted oar blades dropping into river glass in one splash)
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
0–5s: Smooth 50mm side glide as all eight rowers reach cleanly forward in unified rhythm.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, eight blades drop simultaneously into mirror water driving `@PRODUCT_REFERENCE` smoothly ahead.

## Main Production Prompt

### A. Video Objective
Celebrate ultimate team synchronization and early-morning discipline.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Eight synchronized rowers (`@PERSON_REFERENCE`) wearing matching navy racing kits leaning forward in crisp unison. Long sleek racing eight rowing shell (`@PRODUCT_REFERENCE`) with eight painted oar blades dropping into river glass in one splash.

### D. Environment, Physical Geography & Prop Continuity
Misty golden sunrise river course (`@LOCATION_REFERENCE`) bordered by autumn trees. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime gliding smoothly parallel from coaching launch at waterline, 24fps.

### F. Lighting
Warm 4000K golden sunrise piercing river mist and gleaming off wet oars.

### G. Motion, Physics & Action Timing
0–5s: Smooth 50mm side glide as all eight rowers reach cleanly forward in unified rhythm. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, eight blades drop simultaneously into mirror water driving `@PRODUCT_REFERENCE` smoothly ahead.

### H. Audio
Single crisp unified eight-blade catch splash and rhythmic coxswain cadence whisper. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid out-of-sync messy crabbing oars, bent broken shafts, noisy powerboats, or distorted anatomy.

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

- Inspired by 2026 varsity eight rowing sunrise synchronization Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
