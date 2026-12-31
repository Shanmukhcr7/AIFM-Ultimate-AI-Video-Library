# NG-041: Room-Sized Camera Obscura

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Experimental Optics & Color
Concept ID: NG-041
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Photographers, fine artists, and film students
Recommended Platform: Vimeo / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate pre-cinema optical magic by simulating a real room-scale camera obscura.

## Visual Hook

An inverted sunlit city street drifts softly upside-down across a darkened bedroom wall.

## Creative Objective

Create poetic art films, photography promos, and visual essays.

## Why This Concept Works

Inverted live street projections over quiet bedrooms feel timeless and deeply cinematic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Artist lying quietly on white sheets inside darkened bedroom
- `@PRODUCT_REFERENCE` (required): Real-time inverted upside-down city street projection cast across plaster wall via pinhole
- `@LOCATION_REFERENCE` (required): Darkened minimalist room with blackout curtain and single bright pinhole beam
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Artist lying quietly on white sheets inside darkened bedroom)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Darkened minimalist room with blackout curtain and single bright pinhole beam)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Real-time inverted upside-down city street projection cast across plaster wall via pinhole)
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
Artist lies peacefully watching dim plaster ceiling in darkened quiet room.

Scene 2 (7–15s):
Duration: 8 seconds.
Upside-down clouds, trees, and passing silhouettes glide silently across the white wall.

## Main Production Prompt

### A. Video Objective
Create poetic art films, photography promos, and visual essays.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Artist lying quietly on white sheets inside darkened bedroom. Real-time inverted upside-down city street projection cast across plaster wall via pinhole.

### D. Environment, Physical Geography & Prop Continuity
Darkened minimalist room with blackout curtain and single bright pinhole beam. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Wide 24mm tripod shot framing quiet bed and glowing inverted wall projection

### F. Lighting
Near-dark interior lit solely by soft inverted daylight projection across matte plaster

### G. Motion, Physics & Action Timing
Artist lies peacefully watching dim plaster ceiling in darkened quiet room. Upside-down clouds, trees, and passing silhouettes glide silently across the white wall.

### H. Audio
Distant muffled street traffic, quiet room tone, gentle clock tick.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
bright harsh digital TV look, upright non-inverted street, flickering wall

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

- Inspired by Camera obscura optical tributes observed on Vimeo and Behance, 2026-02. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
