# SO-076: Coastal Dawn Cleanup Crew

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Earth Day & Eco Campaigns
Concept ID: SO-076
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Purpose-driven consumers and sustainability teams
Recommended Platform: LinkedIn / Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate Earth Day action rather than hollow corporate pledges.

## Visual Hook

Footprints lead across golden sand as volunteers fill woven recycled bags at sunrise.

## Creative Objective

Showcase brand cleanup partnerships and recycled-ocean-plastic products.

## Why This Concept Works

Action-oriented coastal visuals earn genuine community pride and shares.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Volunteers in matching hemp work gloves collecting driftwood and ocean plastics
- `@PRODUCT_REFERENCE` (required): Recycled-ocean-nylon tote bag and durable woven work gloves
- `@LOCATION_REFERENCE` (required): Expansive golden sunrise shoreline with crisp curling waves
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Volunteers in matching hemp work gloves collecting driftwood and ocean plastics)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Expansive golden sunrise shoreline with crisp curling waves)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Recycled-ocean-nylon tote bag and durable woven work gloves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Volunteers walk along wet mirror-like sand filling durable woven collection sacks.

Scene 2 (10–20s):
Duration: 10 seconds.
Camera pans upward to clean untouched shoreline shimmering under sunrise gold.

## Main Production Prompt

### A. Video Objective
Showcase brand cleanup partnerships and recycled-ocean-plastic products.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Volunteers in matching hemp work gloves collecting driftwood and ocean plastics. Recycled-ocean-nylon tote bag and durable woven work gloves.

### D. Environment, Physical Geography & Prop Continuity
Expansive golden sunrise shoreline with crisp curling waves. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Wide 24mm gimbal tracking low across wet sand reflections at sunrise

### F. Lighting
Warm low golden sunrise rim-lighting ocean spray and volunteers

### G. Motion, Physics & Action Timing
Volunteers walk along wet mirror-like sand filling durable woven collection sacks. Camera pans upward to clean untouched shoreline shimmering under sunrise gold.

### H. Audio
Steady curling ocean surf, crisp sack rustle, hopeful morning seagulls.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
floating garbage artifacts, distorted hands in gloves, flickering horizon

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Purpose-driven Earth Day cleanup reels observed on LinkedIn, 2026-04. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
