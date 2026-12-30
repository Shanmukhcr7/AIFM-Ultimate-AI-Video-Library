# AA-019: Steep Alpine Couloir Narrow Chute Freeride Ski

Category: Action and Adventure
Subcategory: Winter Action
Concept ID: AA-019
Duration: 10 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Freeride ski & action cinema fans
Recommended Platform: YouTube Shorts, Instagram Reels, TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver dizzying big-mountain freeride ski tension.

## Visual Hook

Dropping vertically into a razor-narrow granite snow chute where one turn decides everything.

## Creative Objective

Teach steep downward vertical drop perspective and tight jump-turn slough.

## Why This Concept Works

Steep granite couloir skiing delivers unmatched vertical vertigo.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A fearless freeride skier in cobalt shell jacket dropping cleanly into a razor-narrow rocky snow chute.
- `@PRODUCT_REFERENCE` (required): Twin-tip freeride skis carving tight jump-turns between jagged granite walls.
- `@LOCATION_REFERENCE` (required): Sheer vertical snow-filled alpine granite couloir gleaming in crisp morning light.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A fearless freeride skier in cobalt shell jacket dropping cleanly into a razor-narrow rocky snow chute.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sheer vertical snow-filled alpine granite couloir gleaming in crisp morning light.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Twin-tip freeride skis carving tight jump-turns between jagged granite walls.)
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
Skier taps poles twice at steep cornice lip and drops smoothly into narrow vertical snow chute.

Scene 2 (5–10s):
Duration: 5 seconds.
Skier executes three razor-sharp jump turns throwing sparkling slough down between jagged dark cliffs.

## Main Production Prompt

### A. Video Objective
Teach steep downward vertical drop perspective and tight jump-turn slough.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A fearless freeride skier in cobalt shell jacket dropping cleanly into a razor-narrow rocky snow chute.. Twin-tip freeride skis carving tight jump-turns between jagged granite walls..

### D. Environment, Physical Geography & Prop Continuity
Sheer vertical snow-filled alpine granite couloir gleaming in crisp morning light.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
High 24mm drone follow diving steeply directly behind skier dropping down narrow rock chute.

### F. Lighting
Sharp morning sunlight raking one granite wall bright white against cool icy blue shadow.

### G. Motion, Physics & Action Timing
Skier taps poles twice at steep cornice lip and drops smoothly into narrow vertical snow chute. Skier executes three razor-sharp jump turns throwing sparkling slough down between jagged dark cliffs.

### H. Audio
Crisp edge-carve *SHHHK!* on packed alpine snow, rushing cold wind, faint avalanche slough hiss.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
falling tumbling wipeout, warped skis, extra limbs, watermark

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

- Inspired by Inspired by Chamonix/Matchstick freeride ski shorts on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
