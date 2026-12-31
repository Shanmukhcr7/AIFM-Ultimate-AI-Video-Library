# BA-031: Tiny Apartment Balcony To Boho Jungle

Category: Before-and-After Transformations
Subcategory: Interior & Room Makeovers
Concept ID: BA-031
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Renters, urban plant lovers, apartment creators
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Practical renter-friendly balcony glow-up anchored by exact balcony railing.

## Visual Hook

A cramped gray three-foot concrete balcony becomes a lush sunlit plant sanctuary.

## Creative Objective

Teach believable small-space transformation using snap-in wood tiles and lush potted plants.

## Why This Concept Works

Small-balcony makeovers achieve massive saves among city apartment renters.

## Required References

- `@PRODUCT_REFERENCE` (required): Cramped bare gray apartment balcony turning into lush potted jungle with wooden deck tiles and chair.
- `@LOCATION_REFERENCE` (required): Narrow sunlit urban apartment balcony overlooking neighboring roofs.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Narrow sunlit urban apartment balcony overlooking neighboring roofs.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cramped bare gray apartment balcony turning into lush potted jungle with wooden deck tiles and chair.)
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
Narrow dusty concrete balcony sits bare except for lone plastic bucket.

Scene 2 (7–15s):
Duration: 8 seconds.
Snap-in acacia wood deck tiles, hanging ferns, rattan chair, and warm lantern transform nook completely.

## Main Production Prompt

### A. Video Objective
Teach believable small-space transformation using snap-in wood tiles and lush potted plants.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Cramped bare gray apartment balcony turning into lush potted jungle with wooden deck tiles and chair..

### D. Environment, Physical Geography & Prop Continuity
Narrow sunlit urban apartment balcony overlooking neighboring roofs.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm steady sliding-door threshold push keeping metal balcony rail locked.

### F. Lighting
Warm golden morning sun filtering cheerfully through newly added trailing ivy leaves.

### G. Motion, Physics & Action Timing
Narrow dusty concrete balcony sits bare except for lone plastic bucket. Snap-in acacia wood deck tiles, hanging ferns, rattan chair, and warm lantern transform nook completely.

### H. Audio
Dry concrete echo morphing into gentle rustling leaves and morning city birds.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
balcony doubling impossibly in size, railing vanishing, plastic neon plants, watermark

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

- Inspired by Inspired by renter-friendly balcony glow-up Reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
