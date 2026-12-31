# NG-017: Two-Character Reverse Shot Lock

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Multi-Shot Narrative Pipelines
Concept ID: NG-017
Duration: 30 seconds
Difficulty: Advanced
Format: Multi-Scene (@PERSON_REFERENCE A + B + @LOCATION_REFERENCE)
Target Audience: AIFM narrative filmmakers and scriptwriters
Recommended Platform: YouTube / Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Demonstrate strict AIFM @LOCATION_REFERENCE + dual @PERSON_REFERENCE shot-reverse-shot discipline.

## Visual Hook

A classic shot-reverse-shot dialogue cut where both characters keep identical cups, clothes, and eyelines.

## Creative Objective

Solve the hardest problem in AI narrative filmmaking: spatial continuity across cuts.

## Why This Concept Works

Proving eyeline and prop continuity across cuts unlocks true narrative short films.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Two distinct characters seated across a sunlit corner cafe table in coherent conversation
- `@PRODUCT_REFERENCE` (required): Shot-reverse-shot eyeline, lighting, and wardrobe consistency pipeline
- `@LOCATION_REFERENCE` (required): Sunlit corner bistro window with consistent espresso cups and green awning outside
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Two distinct characters seated across a sunlit corner cafe table in coherent conversation)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit corner bistro window with consistent espresso cups and green awning outside)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Shot-reverse-shot eyeline, lighting, and wardrobe consistency pipeline)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–15s, Scene 2: 15–30s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–15s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (15–30s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–15s):
Duration: 15 seconds.
Character A sets down espresso cup looking camera-right and asks a sharp question.

Scene 2 (15–30s):
Duration: 15 seconds.
Reverse cut to Character B looking camera-left with matching window light and cup placement.

## Main Production Prompt

### A. Video Objective
Solve the hardest problem in AI narrative filmmaking: spatial continuity across cuts.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two distinct characters seated across a sunlit corner cafe table in coherent conversation. Shot-reverse-shot eyeline, lighting, and wardrobe consistency pipeline.

### D. Environment, Physical Geography & Prop Continuity
Sunlit corner bistro window with consistent espresso cups and green awning outside. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Over-shoulder 50mm shot A cutting cleanly on action to reverse over-shoulder 50mm shot B

### F. Lighting
Consistent golden window key coming strictly from camera-left on A and camera-right on B

### G. Motion, Physics & Action Timing
Character A sets down espresso cup looking camera-right and asks a sharp question. Reverse cut to Character B looking camera-left with matching window light and cup placement.

### H. Audio
Coherent two-voice natural conversation (@VOICE_REFERENCE), subtle cafe clink.

### I. Ending
Clean, balanced hero composition at 30s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
flipped lighting direction, disappearing coffee cups, drifting wardrobe colors, eyeline mismatch

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 15s / 15s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Multi-character shot-reverse-shot AI benchmarks observed on YouTube filmmaking channels, 2026-07. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
