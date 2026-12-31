# NG-088: Graphic Novel Ink-Panel Dive

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Stylized Neural Rendering
Concept ID: NG-088
Duration: 15 seconds
Difficulty: Intermediate
Format: First-Last Frame Interpolation
Target Audience: Comic artists, game studios, and storytellers
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Keep authentic hand-inked comic linework and Ben-Day dot shading intact in 3D space.

## Visual Hook

Camera dives straight inside an inked comic gutter into three-dimensional halftone rain.

## Creative Objective

Create graphic novel trailers, indie game intros, and stylized action promos.

## Why This Concept Works

True 3D camera movement inside inked halftone aesthetics feels thrillingly modern.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Trench-coated comic detective turning collar up inside bold inked halftone panel
- `@PRODUCT_REFERENCE` (required): Bold black-ink comic linework and Ben-Day dots coming alive in 3D camera dive
- `@LOCATION_REFERENCE` (required): Printed comic page borders expanding into towering noir inked skyscrapers
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Trench-coated comic detective turning collar up inside bold inked halftone panel)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Printed comic page borders expanding into towering noir inked skyscrapers)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bold black-ink comic linework and Ben-Day dots coming alive in 3D camera dive)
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
Printed open comic book page shows moody inked detective standing inside rain panel.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera dives straight into panel, tilting steeply up towering inked noir skyscrapers.

## Main Production Prompt

### A. Video Objective
Create graphic novel trailers, indie game intros, and stylized action promos.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Trench-coated comic detective turning collar up inside bold inked halftone panel. Bold black-ink comic linework and Ben-Day dots coming alive in 3D camera dive.

### D. Environment, Physical Geography & Prop Continuity
Printed comic page borders expanding into towering noir inked skyscrapers. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Dynamic 24mm push-in piercing straight through white comic-gutter border

### F. Lighting
Stark ink shadows paired with glowing amber halftone window lights

### G. Motion, Physics & Action Timing
Printed open comic book page shows moody inked detective standing inside rain panel. Camera dives straight into panel, tilting steeply up towering inked noir skyscrapers.

### H. Audio
Crisp comic page flip, sudden heavy ink-rain hiss, gritty muted jazz trumpet.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
blurry muddy photoreal mix, scrambled speech-bubble gibberish, broken ink lines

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

- Inspired by Spider-Verse inspired 3D-comic AI dives observed on YouTube Shorts, 2026-05. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
