# CG-087: Personalized Stylized 3D Avatar Desk

Category: 3D Animation and CGI
Subcategory: Personalized 3D CGI
Concept ID: CG-087
Duration: 15 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: AIFM students, 3D creator channels, tech vloggers
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized stylized 3D creator-avatar intro maintaining @PERSON_REFERENCE traits with @VOICE_REFERENCE.

## Visual Hook

An expressive Pixar-stylized 3D version of @PERSON_REFERENCE leans toward the mic to speak.

## Creative Objective

Teach appealing stylized 3D character likeness retention and natural lip-sync.

## Why This Concept Works

Stylized 3D avatars let creators launch faceless-yet-personal high-production channels.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Appealing Pixar-stylized 3D character likeness modeled closely on @PERSON_REFERENCE hairstyle, glasses, and hoodie.
- `@PRODUCT_REFERENCE` (required): Sleek 3D desk microphone and glowing monitor (@PRODUCT_REFERENCE).
- `@LOCATION_REFERENCE` (required): Cozy stylized 3D creator studio room (@LOCATION_REFERENCE) lit by warm desk lamp and neon shelf.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Appealing Pixar-stylized 3D character likeness modeled closely on @PERSON_REFERENCE hairstyle, glasses, and hoodie.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cozy stylized 3D creator studio room (@LOCATION_REFERENCE) lit by warm desk lamp and neon shelf.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek 3D desk microphone and glowing monitor (@PRODUCT_REFERENCE).)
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
Stylized 3D @PERSON_REFERENCE taps mechanical keyboard glancing thoughtfully at monitor.

Scene 2 (7–15s):
Duration: 8 seconds.
Turns smoothly toward camera with warm charismatic grin delivering @VOICE_REFERENCE hook.

## Main Production Prompt

### A. Video Objective
Teach appealing stylized 3D character likeness retention and natural lip-sync.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Appealing Pixar-stylized 3D character likeness modeled closely on @PERSON_REFERENCE hairstyle, glasses, and hoodie.. Sleek 3D desk microphone and glowing monitor (@PRODUCT_REFERENCE)..

### D. Environment, Physical Geography & Prop Continuity
Cozy stylized 3D creator studio room (@LOCATION_REFERENCE) lit by warm desk lamp and neon shelf.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm warm studio desk push locking smoothly onto expressive 3D eyes.

### F. Lighting
Warm 2700K cozy key light balanced by cool cyan monitor bounce on stylized skin.

### G. Motion, Physics & Action Timing
Stylized 3D @PERSON_REFERENCE taps mechanical keyboard glancing thoughtfully at monitor. Turns smoothly toward camera with warm charismatic grin delivering @VOICE_REFERENCE hook.

### H. Audio
Soft mechanical key tap, clean studio room tone, clear engaging @VOICE_REFERENCE voice.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
creepy uncanny valley wax corpse, generic character ignoring @PERSON_REFERENCE, extra fingers, watermark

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

- Inspired by AIFM personalized stylized-3D avatar workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
