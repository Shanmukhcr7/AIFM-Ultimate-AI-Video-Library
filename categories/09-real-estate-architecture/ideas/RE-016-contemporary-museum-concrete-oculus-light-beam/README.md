# RE-016: The Brutalist Concrete Gallery Oculus Sunbeam Drift

Category: Real Estate and Architecture Videos
Subcategory: Civic & Cultural Architecture
Concept ID: RE-016
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Architects, students, and cultural design audiences aged 20–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a monumental contemporary concrete hall (`@LOCATION_REFERENCE`), a circular roof oculus (`@PRODUCT_REFERENCE`) casts a luminous diagonal sunbeam slowly across smooth curved walls.

## Visual Hook

A single circular roof oculus slices a razor-sharp beam of pure daylight down across silent curved concrete walls.

## Creative Objective

Celebrate pure spatial geometry and natural light as architecture's primary material.

## Why This Concept Works

Pure light shafts across monolithic concrete inspire deep architectural awe.

## Required References

- `@PRODUCT_REFERENCE` (required): Circular architectural concrete roof oculus (`@PRODUCT_REFERENCE`) projecting a razor-sharp shaft of daylight across curved board-formed walls
- `@LOCATION_REFERENCE` (required): Silent monumental contemporary concrete gallery hall (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Silent monumental contemporary concrete gallery hall (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Circular architectural concrete roof oculus (`@PRODUCT_REFERENCE`) projecting a razor-sharp shaft of daylight across curved board-formed walls)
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
0–5s: Smooth 24mm low glide across honed terrazzo floor illuminated by sharp bright oval light patch.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera tilts gently up along glowing beam straight toward circular `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Celebrate pure spatial geometry and natural light as architecture's primary material.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Circular architectural concrete roof oculus (`@PRODUCT_REFERENCE`) projecting a razor-sharp shaft of daylight across curved board-formed walls.

### D. Environment, Physical Geography & Prop Continuity
Silent monumental contemporary concrete gallery hall (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide gimbal glide tilting slowly up toward ceiling oculus, 24fps.

### F. Lighting
Crisp 5200K directional sunbeam cutting cleanly through quiet concrete shadow.

### G. Motion, Physics & Action Timing
0–5s: Smooth 24mm low glide across honed terrazzo floor illuminated by sharp bright oval light patch. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera tilts gently up along glowing beam straight toward circular `@PRODUCT_REFERENCE`.

### H. Audio
Quiet spacious concrete hall acoustic silence. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid cluttered exhibition booths, harsh fluorescent exit signs, crooked walls, or flickering concrete.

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

- Inspired by 2026 Tadao-inspired concrete oculus gallery Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
