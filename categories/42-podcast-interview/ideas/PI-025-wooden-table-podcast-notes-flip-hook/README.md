# PI-025: Flipping Handwritten Guest Prep Notes Before Episode

Category: Podcast and Interview Videos
Subcategory: Show Trailers & Episode Hooks
Concept ID: PI-025
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Deep-research podcasters, journalist interviewers
Recommended Platform: Instagram Reels / LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

High-craft preparation teaser building authority before episode drop.

## Visual Hook

Twenty hours of research on one yellow legal pad before hitting record on a 60-minute chat.

## Creative Objective

Deliver tactile paper flip sound and smooth rack focus up to broadcast mic.

## Why This Concept Works

Showing deep interview prep differentiates serious hosts from casual banter.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE host hands flipping yellow legal pad pages beside broadcast microphone.
- `@PRODUCT_REFERENCE` (required): Classic yellow legal pad, fountain pen, and matte-black broadcast microphone.
- `@LOCATION_REFERENCE` (required): Warm walnut podcast desk bathed in crisp studio light.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE host hands flipping yellow legal pad pages beside broadcast microphone.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut podcast desk bathed in crisp studio light.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic yellow legal pad, fountain pen, and matte-black broadcast microphone.)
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
Hands flip thick yellow legal pad page cleanly beside brass fountain pen.

Scene 2 (5–10s):
Duration: 5 seconds.
Focus racks smoothly up to waiting matte-black broadcast mic ready for recording.

## Main Production Prompt

### A. Video Objective
Deliver tactile paper flip sound and smooth rack focus up to broadcast mic.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE host hands flipping yellow legal pad pages beside broadcast microphone.. Classic yellow legal pad, fountain pen, and matte-black broadcast microphone..

### D. Environment, Physical Geography & Prop Continuity
Warm walnut podcast desk bathed in crisp studio light.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm macro over yellow legal pad racking cleanly up to glowing broadcast mic.

### F. Lighting
Warm directional desk light highlighting crisp pen and matte mic grill.

### G. Motion, Physics & Action Timing
Hands flip thick yellow legal pad page cleanly beside brass fountain pen. Focus racks smoothly up to waiting matte-black broadcast mic ready for recording.

### H. Audio
Crisp legal-pad page flip, subtle pen click, warm studio breath before intro.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
illegible giant AI gibberish closeups, messy trash, extra fingers, watermark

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

- Inspired by Inspired by journalist deep-prep podcast teaser reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
