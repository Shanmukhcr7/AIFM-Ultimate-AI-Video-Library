# CG-092: Personalized 3D Isometric World Host

Category: 3D Animation and CGI
Subcategory: Personalized 3D CGI
Concept ID: CG-092
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: Travel & geography YouTubers, AIFM students
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized travel-channel 3D opener placing stylized @PERSON_REFERENCE on a floating miniature world.

## Visual Hook

Stylized 3D @PERSON_REFERENCE stands atop a miniature floating globe introducing the next destination.

## Creative Objective

Teach joyful 3D miniature-globe integration with @PERSON_REFERENCE likeness and @VOICE_REFERENCE.

## Why This Concept Works

Makes geography and travel explainer channels immediately recognizable.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Stylized 3D likeness of @PERSON_REFERENCE standing cheerfully atop floating miniature 3D Earth landmark island.
- `@PRODUCT_REFERENCE` (required): Tiny stylized Eiffel Tower / Taj Mahal / mountain peak miniature around feet.
- `@LOCATION_REFERENCE` (required): Clean sunlit pastel floating 3D miniature diorama (@LOCATION_REFERENCE).
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Stylized 3D likeness of @PERSON_REFERENCE standing cheerfully atop floating miniature 3D Earth landmark island.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean sunlit pastel floating 3D miniature diorama (@LOCATION_REFERENCE).)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tiny stylized Eiffel Tower / Taj Mahal / mountain peak miniature around feet.)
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
Cute floating 3D Earth island spins gently showing miniature pastel mountains and landmarks.

Scene 2 (7–15s):
Duration: 8 seconds.
Stylized 3D @PERSON_REFERENCE waves warmly from hilltop delivering upbeat @VOICE_REFERENCE intro.

## Main Production Prompt

### A. Video Objective
Teach joyful 3D miniature-globe integration with @PERSON_REFERENCE likeness and @VOICE_REFERENCE.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Stylized 3D likeness of @PERSON_REFERENCE standing cheerfully atop floating miniature 3D Earth landmark island.. Tiny stylized Eiffel Tower / Taj Mahal / mountain peak miniature around feet..

### D. Environment, Physical Geography & Prop Continuity
Clean sunlit pastel floating 3D miniature diorama (@LOCATION_REFERENCE).. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm smooth orbital tilt gliding around floating 3D landmark island.

### F. Lighting
Bright cheerful sunlit studio global illumination.

### G. Motion, Physics & Action Timing
Cute floating 3D Earth island spins gently showing miniature pastel mountains and landmarks. Stylized 3D @PERSON_REFERENCE waves warmly from hilltop delivering upbeat @VOICE_REFERENCE intro.

### H. Audio
Playful upbeat travel marimba chime, gentle breeze, clear @VOICE_REFERENCE greeting.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
creepy realistic giant crushing people, broken warped globe, identity drift, watermark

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

- Inspired by AIFM personalized 3D-travel-globe workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
