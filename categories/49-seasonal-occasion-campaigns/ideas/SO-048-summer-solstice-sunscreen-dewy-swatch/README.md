# SO-048: Summer SPF Dewy Glass Swatch

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Summer Seasonal
Concept ID: SO-048
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Skincare shoppers and summer beauty buyers
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Solve the #1 summer sunscreen objection visually in one continuous sunlit blend.

## Visual Hook

A rich cream ribbon melts completely clear across sunlit skin with zero chalky cast.

## Creative Objective

Drive summer SPF and lightweight skincare conversions.

## Why This Concept Works

Real-time zero-white-cast proof is the highest-converting summer skincare hook.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator in sunlit bathroom applying invisible-finish mineral SPF without white cast
- `@PRODUCT_REFERENCE` (required): Matte-coral SPF 50 sunscreen tube with silky translucent gel-cream swatch
- `@LOCATION_REFERENCE` (required): Bright terracotta-tiled sunlit balcony bathroom with tropical shadows
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator in sunlit bathroom applying invisible-finish mineral SPF without white cast)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright terracotta-tiled sunlit balcony bathroom with tropical shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-coral SPF 50 sunscreen tube with silky translucent gel-cream swatch)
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
Creator squeezes two smooth fingers of airy sunscreen ribbon onto cheek.

Scene 2 (7–15s):
Duration: 8 seconds.
Fingertips blend gently in circles, leaving a luminous translucent glow in sunlight.

## Main Production Prompt

### A. Video Objective
Drive summer SPF and lightweight skincare conversions.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator in sunlit bathroom applying invisible-finish mineral SPF without white cast. Matte-coral SPF 50 sunscreen tube with silky translucent gel-cream swatch.

### D. Environment, Physical Geography & Prop Continuity
Bright terracotta-tiled sunlit balcony bathroom with tropical shadows. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 50mm mirror-angle close-up highlighting sunlit cheek dewy finish

### F. Lighting
Crisp natural morning sunlight angled across skin texture and glass tiles

### G. Motion, Physics & Action Timing
Creator squeezes two smooth fingers of airy sunscreen ribbon onto cheek. Fingertips blend gently in circles, leaving a luminous translucent glow in sunlight.

### H. Audio
Soft bottle cap snap, gentle fingertips glide, warm morning breeze.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
chalky gray streaks, plastic airbrushed skin, extra fingers, morphing tube label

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

- Inspired by No-white-cast SPF swatch hooks observed on TikTok and Instagram, 2026-06. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
