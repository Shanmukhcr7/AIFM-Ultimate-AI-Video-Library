# PL-019: Quiet Rainy-Evening Deep-Work Coding & Tea Setup

Category: Professional Lifestyle Videos
Subcategory: Tech, Remote Work & Deep Focus
Concept ID: PL-019
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Data scientists, grad students, night-owl builders
Recommended Platform: TikTok / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Atmospheric evening deep-work aesthetic.

## Visual Hook

Rain tapping glass, warm amber monitor bar, and two uninterrupted hours of deep flow.

## Creative Objective

Deliver cozy monitor-lightbar glow and soothing raindrop bokeh.

## Why This Concept Works

Cozy rainy-night desk setups consistently rack up millions of Study/Work-With-Me loops.

## Required References

- `@PRODUCT_REFERENCE` (required): Warm amber monitor lightbar illuminating sleek desk, steaming green tea, and rainy glass.
- `@LOCATION_REFERENCE` (required): Cozy high-rise home workspace overlooking rain-streaked evening city.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cozy high-rise home workspace overlooking rain-streaked evening city.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm amber monitor lightbar illuminating sleek desk, steaming green tea, and rainy glass.)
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
Gentle raindrops streak down tall glass beside steaming stoneware mug of green tea.

Scene 2 (7–15s):
Duration: 8 seconds.
Hands rest lightly on sleek mechanical keyboard bathed in cozy warm monitor-bar glow.

## Main Production Prompt

### A. Video Objective
Deliver cozy monitor-lightbar glow and soothing raindrop bokeh.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Warm amber monitor lightbar illuminating sleek desk, steaming green tea, and rainy glass..

### D. Environment, Physical Geography & Prop Continuity
Cozy high-rise home workspace overlooking rain-streaked evening city.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow serene glide across glowing warm keyboard toward rainy city window.

### F. Lighting
Warm 2700K monitor lightbar contrasting cool rainy midnight window blue.

### G. Motion, Physics & Action Timing
Gentle raindrops streak down tall glass beside steaming stoneware mug of green tea. Hands rest lightly on sleek mechanical keyboard bathed in cozy warm monitor-bar glow.

### H. Audio
Soothing steady rain on window glass, soft gentle keystrokes, deep calm silence.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
blinding neon RGB glare, messy trash wrappers, garbled screen text, watermark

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

- Inspired by Inspired by rainy-night DeskSetup & Deep-Work TikToks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
