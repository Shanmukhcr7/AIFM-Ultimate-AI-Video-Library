# RE-077: The Coastal Cliffside Glass Funicular Lift Descent

Category: Real Estate and Architecture Videos
Subcategory: Smart Homes & Living Tech
Concept ID: RE-077
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Ultra-prime coastal buyers and engineering fans aged 30–65
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

From inside a frameless glass-and-bronze cliffside funicular (`@PRODUCT_REFERENCE`), the camera glides steadily down steep granite rock toward a private turquoise ocean cove (`@LOCATION_REFERENCE`).

## Visual Hook

A frameless glass-and-bronze cliffside funicular descends smoothly along coastal rock—carrying passengers straight to a private turquoise cove.

## Creative Objective

Showcase extraordinary hillside engineering solving cliff access effortlessly.

## Why This Concept Works

Glass cliffside funicular POVs deliver instant jaw-dropping engineering allure.

## Required References

- `@PRODUCT_REFERENCE` (required): Frameless glass-and-bronze hillside funicular elevator cab (`@PRODUCT_REFERENCE`) gliding smoothly down a steep coastal cliff rail
- `@LOCATION_REFERENCE` (required): Dramatic rocky turquoise ocean cove (`@LOCATION_REFERENCE`) far below luxury cliffside residence
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dramatic rocky turquoise ocean cove (`@LOCATION_REFERENCE`) far below luxury cliffside residence)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Frameless glass-and-bronze hillside funicular elevator cab (`@PRODUCT_REFERENCE`) gliding smoothly down a steep coastal cliff rail)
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
0–5s: Smooth 24mm downward glide inside glass funicular (`@PRODUCT_REFERENCE`) passing sunlit coastal succulents.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, cab settles smoothly toward private stone beach dock and turquoise waves.

## Main Production Prompt

### A. Video Objective
Showcase extraordinary hillside engineering solving cliff access effortlessly.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Frameless glass-and-bronze hillside funicular elevator cab (`@PRODUCT_REFERENCE`) gliding smoothly down a steep coastal cliff rail.

### D. Environment, Physical Geography & Prop Continuity
Dramatic rocky turquoise ocean cove (`@LOCATION_REFERENCE`) far below luxury cliffside residence. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide locked POV inside descending glass cab looking out to ocean cove, 24fps.

### F. Lighting
Bright crisp 5000K coastal afternoon sun gleaming off turquoise cove below.

### G. Motion, Physics & Action Timing
0–5s: Smooth 24mm downward glide inside glass funicular (`@PRODUCT_REFERENCE`) passing sunlit coastal succulents. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, cab settles smoothly toward private stone beach dock and turquoise waves.

### H. Audio
Whisper-quiet electric funicular hum and rising rhythmic ocean surf below. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid violent mechanical rattle, rusty industrial scaffolding, crowded public beach, or flickering waves.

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

- Inspired by 2026 luxury coastal cliffside glass funicular Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
