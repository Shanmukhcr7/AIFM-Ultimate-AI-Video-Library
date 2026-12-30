# RE-001: The Cantilevered Concrete Residence Pool Twilight Reveal

Category: Real Estate and Architecture Videos
Subcategory: Modern Luxury Villas
Concept ID: RE-001
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Luxury homebuyers and architectural collectors aged 30–65
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a hillside ridge at blue hour (`@LOCATION_REFERENCE`), the camera glides smoothly across a mirror-still infinity pool toward a cantilevered concrete residence (`@PRODUCT_REFERENCE`).

## Visual Hook

Warm interior walnut light glows through cantilevered floor-to-ceiling glass—hovering effortlessly above a mirror-still pool at twilight.

## Creative Objective

Showcase dramatic structural engineering and warm glass-in-twilight appeal.

## Why This Concept Works

Warm interior lighting inside cool blue-hour architecture is real estate's highest-converting hero look.

## Required References

- `@PRODUCT_REFERENCE` (required): Board-formed architectural concrete cantilevered residence (`@PRODUCT_REFERENCE`) glowing warmly through floor-to-ceiling glass over a mirror infinity pool
- `@LOCATION_REFERENCE` (required): Elevated pine hillside ridge (`@LOCATION_REFERENCE`) at calm cobalt blue-hour twilight
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Elevated pine hillside ridge (`@LOCATION_REFERENCE`) at calm cobalt blue-hour twilight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Board-formed architectural concrete cantilevered residence (`@PRODUCT_REFERENCE`) glowing warmly through floor-to-ceiling glass over a mirror infinity pool)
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
0–5s: Smooth 24mm low glide along mirror-still pool reflecting glowing glass facade (`@PRODUCT_REFERENCE`).

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera rises gently to frame the full cantilevered volume floating over hillside pines.

## Main Production Prompt

### A. Video Objective
Showcase dramatic structural engineering and warm glass-in-twilight appeal.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Board-formed architectural concrete cantilevered residence (`@PRODUCT_REFERENCE`) glowing warmly through floor-to-ceiling glass over a mirror infinity pool.

### D. Environment, Physical Geography & Prop Continuity
Elevated pine hillside ridge (`@LOCATION_REFERENCE`) at calm cobalt blue-hour twilight. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide architectural gimbal glide skimming low across pool coping, 24fps.

### F. Lighting
Cool 6400K cobalt twilight balanced with warm 3000K architectural soffit and interior light.

### G. Motion, Physics & Action Timing
0–5s: Smooth 24mm low glide along mirror-still pool reflecting glowing glass facade (`@PRODUCT_REFERENCE`). 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera rises gently to frame the full cantilevered volume floating over hillside pines.

### H. Audio
Hushed evening hillside breeze and gentle pool edge water lap. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid warped tilted structural columns, harsh white floodlights, cluttered patio furniture, or flickering glass.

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

- Inspired by 2026 cantilevered modern concrete villa twilight Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
