# MV-041: Tailor Needle Thread Midnight Stitch

Category: Motivational Videos
Subcategory: Daily Hustle
Concept ID: MV-041
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Artisan entrepreneurs, fashion makers, heritage storytellers
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Pride in unseen craftsmanship: finishing every hidden seam neatly when the city sleeps.

## Visual Hook

Steady fingers pull one razor-clean silk stitch through dark wool under a lone hanging bulb.

## Creative Objective

Teach fine macro needle-and-thread motion under warm overhead task light.

## Why This Concept Works

Quiet artisan dedication resonates strongly with craftsmanship audiences.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Master tailor in round spectacles (@PERSON_REFERENCE) working steadily beneath warm hanging workshop bulb.
- `@PRODUCT_REFERENCE` (required): Fine silver needle pulling crisp silk thread through deep navy wool lapel.
- `@LOCATION_REFERENCE` (required): Quiet midnight tailoring workshop lined with rolled wool bolts and wooden mannequins.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Master tailor in round spectacles (@PERSON_REFERENCE) working steadily beneath warm hanging workshop bulb.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet midnight tailoring workshop lined with rolled wool bolts and wooden mannequins.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fine silver needle pulling crisp silk thread through deep navy wool lapel.)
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
Silver needle dips neatly into crisp navy wool pulling taut silk thread cleanly.

Scene 2 (7–15s):
Duration: 8 seconds.
Tailor snips thread briskly with brass shears, smooths lapel proudly, and nods quietly.

## Main Production Prompt

### A. Video Objective
Teach fine macro needle-and-thread motion under warm overhead task light.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Master tailor in round spectacles (@PERSON_REFERENCE) working steadily beneath warm hanging workshop bulb.. Fine silver needle pulling crisp silk thread through deep navy wool lapel..

### D. Environment, Physical Geography & Prop Continuity
Quiet midnight tailoring workshop lined with rolled wool bolts and wooden mannequins.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm macro glide from gleaming needle eye up to focused spectacle reflections.

### F. Lighting
Warm 2700K hanging workshop cone bulb illuminating dark wool texture against shadowed shelves.

### G. Motion, Physics & Action Timing
Silver needle dips neatly into crisp navy wool pulling taut silk thread cleanly. Tailor snips thread briskly with brass shears, smooths lapel proudly, and nods quietly.

### H. Audio
Soft silk thread pull whisper, crisp brass shear snip, quiet ticking wall clock.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
giant comical sewing needle, mangled fingers, blurry melting fabric bolts, watermark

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

- Inspired by Inspired by master-artisan craft shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
