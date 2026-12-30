# FG-047: The Turf Hand-Over-Hand Heavy Sled Rope Pull

Category: Fitness and Gym Promotions
Subcategory: Strength & Powerlifting
Concept ID: FG-047
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Hybrid athletes and functional conditioning fans aged 20–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a dark indoor turf lane (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` braces low and pulls a weighted steel sled smoothly closer hand-over-hand along thick hemp rope (`@PRODUCT_REFERENCE`).

## Visual Hook

Thick natural hemp rope pulls hand-over-hand—dragging sixty kilos of loaded steel sled smoothly across dark turf.

## Creative Objective

Showcase raw pulling grit and posterior-chain conditioning.

## Why This Concept Works

Hand-over-hand rope pulls create compelling foreground-to-background tension.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Athlete (`@PERSON_REFERENCE`) braced low in athletic stance pulling hand-over-hand
- `@PRODUCT_REFERENCE` (required): Thick natural manila hemp conditioning rope (`@PRODUCT_REFERENCE`) attached to a loaded steel turf sled gliding steadily closer
- `@LOCATION_REFERENCE` (required): Long dark indoor turf conditioning track (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Athlete (`@PERSON_REFERENCE`) braced low in athletic stance pulling hand-over-hand)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Long dark indoor turf conditioning track (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick natural manila hemp conditioning rope (`@PRODUCT_REFERENCE`) attached to a loaded steel turf sled gliding steadily closer)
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
0–4s: Low 35mm tracking shot as `@PERSON_REFERENCE` braces feet and hauls taut `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, heavy loaded sled glides steadily forward across turf as coiled rope stacks cleanly.

## Main Production Prompt

### A. Video Objective
Showcase raw pulling grit and posterior-chain conditioning.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Athlete (`@PERSON_REFERENCE`) braced low in athletic stance pulling hand-over-hand. Thick natural manila hemp conditioning rope (`@PRODUCT_REFERENCE`) attached to a loaded steel turf sled gliding steadily closer.

### D. Environment, Physical Geography & Prop Continuity
Long dark indoor turf conditioning track (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime low to turf looking past coiled rope toward pulling athlete, 24fps.

### F. Lighting
Crisp 4600K overhead linear track lighting highlighting taut hemp fibers and forearm grip.

### G. Motion, Physics & Action Timing
0–4s: Low 35mm tracking shot as `@PERSON_REFERENCE` braces feet and hauls taut `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, heavy loaded sled glides steadily forward across turf as coiled rope stacks cleanly.

### H. Audio
Crisp hemp fiber creak, weighted sled turf hiss, and rhythmic exhale. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid detached floating rope ends, rubbery bent sled, extra arms, or distorted hands.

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

- Inspired by 2026 turf hand-over-hand sled rope pull Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
