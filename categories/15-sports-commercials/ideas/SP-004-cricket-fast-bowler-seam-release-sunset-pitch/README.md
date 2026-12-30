# SP-004: The Fast Bowler Leather Ball Seam Release & Stump Shatter

Category: Sports Commercials
Subcategory: Cricket & Heritage Pitch
Concept ID: SP-004
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Cricket fans and sportswear/equipment buyers across India & global markets aged 14–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit oval cricket pitch (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` releases a shiny crimson leather cricket ball (`@PRODUCT_REFERENCE`) with upright seam, shattering the off-stump cleanly.

## Visual Hook

Upright white stitched seam spins cleanly off fingertips—racing down twenty-two yards to send off-stump cartwheeling in golden sun.

## Creative Objective

Capture iconic fast-bowling speed and tactile leather seam precision.

## Why This Concept Works

Upright seam release + cartwheeling timber stumps is pure cricket drama.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Fast bowler (`@PERSON_REFERENCE`) wearing crisp cream cricket whites charging through golden dust
- `@PRODUCT_REFERENCE` (required): Shiny crimson four-piece leather cricket ball (`@PRODUCT_REFERENCE`) with raised white stitched seam spinning off fingertips
- `@LOCATION_REFERENCE` (required): Sunlit oval cricket pitch (`@LOCATION_REFERENCE`) bathed in warm late-afternoon golden light
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Fast bowler (`@PERSON_REFERENCE`) wearing crisp cream cricket whites charging through golden dust)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit oval cricket pitch (`@LOCATION_REFERENCE`) bathed in warm late-afternoon golden light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Shiny crimson four-piece leather cricket ball (`@PRODUCT_REFERENCE`) with raised white stitched seam spinning off fingertips)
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
0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` snaps wrist smoothly, releasing upright stitched `@PRODUCT_REFERENCE`.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, crimson ball pitches cleanly and sends wooden off-stump flying backward.

## Main Production Prompt

### A. Video Objective
Capture iconic fast-bowling speed and tactile leather seam precision.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Fast bowler (`@PERSON_REFERENCE`) wearing crisp cream cricket whites charging through golden dust. Shiny crimson four-piece leather cricket ball (`@PRODUCT_REFERENCE`) with raised white stitched seam spinning off fingertips.

### D. Environment, Physical Geography & Prop Continuity
Sunlit oval cricket pitch (`@LOCATION_REFERENCE`) bathed in warm late-afternoon golden light. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm prime tracking from bowler's release hand to shattering wooden stumps, 24fps.

### F. Lighting
Warm 4200K golden late-afternoon sun glinting off polished crimson leather.

### G. Motion, Physics & Action Timing
0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` snaps wrist smoothly, releasing upright stitched `@PRODUCT_REFERENCE`. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, crimson ball pitches cleanly and sends wooden off-stump flying backward.

### H. Audio
Crisp spike-on-pitch thud and sharp wooden stump crack-shatter. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid bent rubbery bowling arm, floating detached bails before impact, garbled jersey logos, or distorted fingers.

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

- Inspired by 2026 Indian cricket fast-bowler seam release Shorts. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
