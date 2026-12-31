# RI-015: Doorway Step-Through Continuity Using @PREVIOUS_SCENE_LAST_FRAME

Category: Realistic AI Human Identity Videos
Subcategory: Scene-to-Scene Frame Continuity
Concept ID: RI-015
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: AI filmmakers building multi-room tours, AIFM students
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Two-scene threshold continuity workflow.

## Visual Hook

Bridge two totally different environments cleanly through one doorway using @PREVIOUS_SCENE_LAST_FRAME.

## Creative Objective

Maintain exact @PERSON_REFERENCE and @OUTFIT_REFERENCE across indoor-outdoor exposure shift.

## Why This Concept Works

Threshold doorways hide generation seams naturally.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE opening wooden studio door then stepping into @LOCATION_REFERENCE garden.
- `@PRODUCT_REFERENCE` (required): Oak doorway bridging indoor studio into sunlit outdoor terrace via @PREVIOUS_SCENE_LAST_FRAME.
- `@LOCATION_REFERENCE` (required): Indoor studio transitioning seamlessly to @LOCATION_REFERENCE terrace.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE opening wooden studio door then stepping into @LOCATION_REFERENCE garden.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Indoor studio transitioning seamlessly to @LOCATION_REFERENCE terrace.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Oak doorway bridging indoor studio into sunlit outdoor terrace via @PREVIOUS_SCENE_LAST_FRAME.)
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
@PERSON_REFERENCE turns brass doorknob swinging indoor studio door open.

Scene 2 (10–20s):
Duration: 10 seconds.
Using @PREVIOUS_SCENE_LAST_FRAME, steps smoothly out onto sunlit @LOCATION_REFERENCE terrace.

## Main Production Prompt

### A. Video Objective
Maintain exact @PERSON_REFERENCE and @OUTFIT_REFERENCE across indoor-outdoor exposure shift.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE opening wooden studio door then stepping into @LOCATION_REFERENCE garden.. Oak doorway bridging indoor studio into sunlit outdoor terrace via @PREVIOUS_SCENE_LAST_FRAME..

### D. Environment, Physical Geography & Prop Continuity
Indoor studio transitioning seamlessly to @LOCATION_REFERENCE terrace.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm smooth follow stepping smoothly through open wooden door.

### F. Lighting
Warm indoor room light transitioning cleanly to bright outdoor morning sun.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE turns brass doorknob swinging indoor studio door open. Using @PREVIOUS_SCENE_LAST_FRAME, steps smoothly out onto sunlit @LOCATION_REFERENCE terrace.

### H. Audio
Crisp brass latch *CLICK*, indoor-to-outdoor acoustic shift into cheerful birdsong.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
morphing outfit color at threshold, teleporting door frame, extra limbs, watermark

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

- Inspired by Inspired by AIFM threshold-continuity multi-scene guides (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
