# CG-088: Personalized 3D Sci-Fi Astronaut Visor

Category: 3D Animation and CGI
Subcategory: Personalized 3D CGI
Concept ID: CG-088
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Sci-fi creators, tech explainers, AIFM students
Recommended Platform: YouTube Shorts / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized sci-fi CGI host shot placing @PERSON_REFERENCE inside photorealistic 3D spacesuit.

## Visual Hook

Blue Earthlight reflects across @PERSON_REFERENCE face inside a sleek 3D orbital helmet.

## Creative Objective

Teach realistic curved helmet glass reflections without obscuring @PERSON_REFERENCE identity.

## Why This Concept Works

Space-helmet CGI host intros elevate science and futurism channels instantly.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) visible clearly inside illuminated glass helmet of sleek 3D spacesuit.
- `@PRODUCT_REFERENCE` (required): Hyper-detailed white-and-titanium 3D spacesuit helmet with soft internal HUD light.
- `@LOCATION_REFERENCE` (required): Orbital spacecraft observation window overlooking glowing curved blue Earth (@LOCATION_REFERENCE).
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) visible clearly inside illuminated glass helmet of sleek 3D spacesuit.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Orbital spacecraft observation window overlooking glowing curved blue Earth (@LOCATION_REFERENCE).)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hyper-detailed white-and-titanium 3D spacesuit helmet with soft internal HUD light.)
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
Curved blue Earth horizon glows behind sleek 3D spacecraft observation dome.

Scene 2 (7–15s):
Duration: 8 seconds.
@PERSON_REFERENCE turns calmly inside glowing visor delivering awe-inspired @VOICE_REFERENCE narration.

## Main Production Prompt

### A. Video Objective
Teach realistic curved helmet glass reflections without obscuring @PERSON_REFERENCE identity.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) visible clearly inside illuminated glass helmet of sleek 3D spacesuit.. Hyper-detailed white-and-titanium 3D spacesuit helmet with soft internal HUD light..

### D. Environment, Physical Geography & Prop Continuity
Orbital spacecraft observation window overlooking glowing curved blue Earth (@LOCATION_REFERENCE).. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow orbital push framing @PERSON_REFERENCE inside helmet against glowing Earth.

### F. Lighting
Soft warm internal helmet chin-LED illuminating face cleanly against cool blue Earthshine.

### G. Motion, Physics & Action Timing
Curved blue Earth horizon glows behind sleek 3D spacecraft observation dome. @PERSON_REFERENCE turns calmly inside glowing visor delivering awe-inspired @VOICE_REFERENCE narration.

### H. Audio
Quiet pressurized spacesuit air hum, deep ethereal cosmic chord, clear @VOICE_REFERENCE voice.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
opaque solid gold mirror visor hiding face, identity drift on @PERSON_REFERENCE, extra arms, watermark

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

- Inspired by AIFM personalized 3D-space-host workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
