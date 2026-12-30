# EP-071: Science Museum & Academy Planetarium Wonder

Category: Educational Promotional Videos
Subcategory: Science Museums & Camps
Concept ID: EP-071
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Families, school field-trip coordinators
Recommended Platform: Instagram Reels, Facebook, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Promote summer science camps, museum memberships, and STEM outreach.

## Visual Hook

Starlight reflecting purely in a child's wide-eyed pupils beneath a sweeping planetarium dome.

## Creative Objective

Drive family ticket bookings and school camp enrollments.

## Why This Concept Works

Genuine childhood awe reflected in starlit eyes needs zero sales copy.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 9-year-old girl tilting her head back in wide-eyed awe inside a dark starry dome.
- `@PRODUCT_REFERENCE` (required): Sweeping overhead planetarium dome projecting crisp star constellations.
- `@LOCATION_REFERENCE` (required): Dark domed science center planetarium theater with reclined seats.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 9-year-old girl tilting her head back in wide-eyed awe inside a dark starry dome.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark domed science center planetarium theater with reclined seats.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sweeping overhead planetarium dome projecting crisp star constellations.)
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
Child leans back comfortably in dome seat, eyes reflecting crisp twinkling overhead stars.

Scene 2 (5–10s):
Duration: 5 seconds.
Child points gently upward in quiet wonder as nebula swirls softly across the ceiling.

## Main Production Prompt

### A. Video Objective
Drive family ticket bookings and school camp enrollments.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 9-year-old girl tilting her head back in wide-eyed awe inside a dark starry dome.. Sweeping overhead planetarium dome projecting crisp star constellations..

### D. Environment, Physical Geography & Prop Continuity
Dark domed science center planetarium theater with reclined seats.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm upward arc from child's starlit eyes toward the sweeping constellation dome.

### F. Lighting
Soft cool blue-gold starfield dome light gently illuminating the child's upturned face.

### G. Motion, Physics & Action Timing
Child leans back comfortably in dome seat, eyes reflecting crisp twinkling overhead stars. Child points gently upward in quiet wonder as nebula swirls softly across the ceiling.

### H. Audio
Gentle hushed 'Whoa...', tranquil sweeping cosmic synth wash.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
scary flashing strobe lights, distorted child face, extra fingers, watermark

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

- Inspired by Inspired by planetarium & science-camp spots on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
