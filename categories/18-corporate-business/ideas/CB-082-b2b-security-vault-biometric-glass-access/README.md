# CB-082: Enterprise Data Vault Biometric Glass Turnstile

Category: Corporate and Business Promotions
Subcategory: Physical Security Tech
Concept ID: CB-082
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Corporate facilities, data center security directors
Recommended Platform: LinkedIn, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show enterprise physical security that feels like effortless luxury hospitality, not airport friction.

## Visual Hook

Seamless zero-stop walk through biometric glass gates parting silently in half a second.

## Creative Objective

Sell touchless biometric access control to Class-A office buildings.

## Why This Concept Works

Zero-stop stride proves frictionless throughput visually.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A crisp-dressed 35-year-old executive walking smoothly through brushed-steel biometric speed-gates.
- `@PRODUCT_REFERENCE` (required): Minimalist brushed-steel optical turnstile with frameless glass wings and emerald wave sensor.
- `@LOCATION_REFERENCE` (required): Spotless travertine corporate headquarters lobby with high sunlit atrium.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A crisp-dressed 35-year-old executive walking smoothly through brushed-steel biometric speed-gates.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Spotless travertine corporate headquarters lobby with high sunlit atrium.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist brushed-steel optical turnstile with frameless glass wings and emerald wave sensor.)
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
Executive approaches briskly; discreet optical sensor flashes soft emerald without breaking stride.

Scene 2 (5–10s):
Duration: 5 seconds.
Frameless glass barriers glide open silently as the executive walks effortlessly into the sunlit atrium.

## Main Production Prompt

### A. Video Objective
Sell touchless biometric access control to Class-A office buildings.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A crisp-dressed 35-year-old executive walking smoothly through brushed-steel biometric speed-gates.. Minimalist brushed-steel optical turnstile with frameless glass wings and emerald wave sensor..

### D. Environment, Physical Geography & Prop Continuity
Spotless travertine corporate headquarters lobby with high sunlit atrium.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 35mm Steadicam glide leading ahead of the walking executive through the gate.

### F. Lighting
Bright sunlit lobby travertine with subtle emerald status strip on brushed steel.

### G. Motion, Physics & Action Timing
Executive approaches briskly; discreet optical sensor flashes soft emerald without breaking stride. Frameless glass barriers glide open silently as the executive walks effortlessly into the sunlit atrium.

### H. Audio
Soft crisp glass glide, tiny subtle emerald chime, confident footsteps on stone.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
colliding glass doors, distorted legs, flickering reflections, watermark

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

- Inspired by Inspired by smart-building security demos on LinkedIn (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
