# HT-097: Moonlit Bedroom Sheer Curtain Unseen Breeze

Category: Horror and Thriller
Subcategory: Minimalist Horror
Concept ID: HT-097
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Atmospheric horror & suspense fans
Recommended Platform: TikTok, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver minimalist atmospheric dread with zero CGI monsters.

## Visual Hook

Sheer bedroom curtains billowing inward gently — even though the heavy window behind them is latched shut.

## Creative Objective

Teach subtle human-like outline pressing briefly behind billowing sheer curtain.

## Why This Concept Works

Closed windows with billowing curtains break physical logic quietly.

## Required References

- `@PRODUCT_REFERENCE` (required): Floor-length white sheer linen curtains billowing softly over closed glass window.
- `@LOCATION_REFERENCE` (required): Quiet moonlit bedroom at 3 AM.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet moonlit bedroom at 3 AM.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Floor-length white sheer linen curtains billowing softly over closed glass window.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
White sheer curtains billow inward gently in cold blue midnight moonlight despite latched window.

Scene 2 (4–8s):
Duration: 4 seconds.
Curtain drapes briefly around subtle unseen standing shoulder outline before falling flat still.

## Main Production Prompt

### A. Video Objective
Teach subtle human-like outline pressing briefly behind billowing sheer curtain.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Floor-length white sheer linen curtains billowing softly over closed glass window..

### D. Environment, Physical Geography & Prop Continuity
Quiet moonlit bedroom at 3 AM.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm push-in across quiet moonlit bed toward billowing white sheer curtain.

### F. Lighting
Cool pale silver moonlight shining sharply behind translucent white linen curtain.

### G. Motion, Physics & Action Timing
White sheer curtains billow inward gently in cold blue midnight moonlight despite latched window. Curtain drapes briefly around subtle unseen standing shoulder outline before falling flat still.

### H. Audio
Soft eerie linen rustle, quiet dead-silent midnight room, soft breath.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
jumping monster tearing curtain, bright daylight, flickering strobes, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by minimalist bedroom-curtain horror shorts on TikTok (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
