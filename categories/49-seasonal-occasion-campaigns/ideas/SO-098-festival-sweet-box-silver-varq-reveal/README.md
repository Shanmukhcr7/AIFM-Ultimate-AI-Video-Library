# SO-098: Festive Artisanal Sweet Box Lift

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Festival Seasonal Campaigns
Concept ID: SO-098
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Corporate gifting, gourmet sweets, and festive buyers
Recommended Platform: Instagram Reels / LinkedIn / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Elevate corporate and family festive sweet hampers with luxury unboxing geometry.

## Visual Hook

A rigid emerald-and-gold drawer slides smoothly open, revealing jewel-cut pistachio sweets.

## Creative Objective

Drive corporate Diwali/Eid/New Year gourmet gift box orders.

## Why This Concept Works

Smooth drawer unboxing highlights packaging luxury for corporate buyers.

## Required References

- `@PRODUCT_REFERENCE` (required): Jewel-box assortment of pistachio-rose mithai topped with delicate edible silver leaf
- `@LOCATION_REFERENCE` (required): Warm sandstone console beside brass diya glow and fresh jasmine buds
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sandstone console beside brass diya glow and fresh jasmine buds)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Jewel-box assortment of pistachio-rose mithai topped with delicate edible silver leaf)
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
Fingers pull the satin tassel, sliding the emerald rigid drawer effortlessly open.

Scene 2 (7–15s):
Duration: 8 seconds.
Clean grid of saffron, rose, and pistachio confections gleams in warm brass light.

## Main Production Prompt

### A. Video Objective
Drive corporate Diwali/Eid/New Year gourmet gift box orders.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Jewel-box assortment of pistachio-rose mithai topped with delicate edible silver leaf.

### D. Environment, Physical Geography & Prop Continuity
Warm sandstone console beside brass diya glow and fresh jasmine buds. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
45-degree 85mm macro push-in tracking the sliding rigid gift drawer

### F. Lighting
Warm 2700K directional key light catching delicate silver leaf and pistachio greens

### G. Motion, Physics & Action Timing
Fingers pull the satin tassel, sliding the emerald rigid drawer effortlessly open. Clean grid of saffron, rose, and pistachio confections gleams in warm brass light.

### H. Audio
Crisp rigid cardstock slide, delicate satin tassel brush, soft festive chime.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
melted sloppy sweets, crooked grid dividers, garbled foil box text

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

- Inspired by Luxury Indian gourmet gifting reels observed on Instagram and LinkedIn, 2025-10. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
