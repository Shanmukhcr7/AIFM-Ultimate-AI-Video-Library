# NG-016: Autonomous Shadow Escape

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Surreal & Poetic Metaphors
Concept ID: NG-016
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Short-film directors, dancers, and indie music artists
Recommended Platform: Instagram Reels / TikTok / Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver high-concept surreal storytelling using simple hard-light shadow separation.

## Visual Hook

The person stands completely frozen—yet their crisp shadow leaps into an expressive solo.

## Creative Objective

Create poetic music videos, mental-health metaphors, and viral visual hooks.

## Why This Concept Works

Simple sunlit shadow divergence looks impossible without noisy VFX clutter.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Minimalist dancer standing completely still in sharp spotlight while shadow dances solo
- `@PRODUCT_REFERENCE` (required): Poetic silhouette divergence effect on sunlit plaster wall
- `@LOCATION_REFERENCE` (required): Stark sunlit Mediterranean plaster wall and limestone floor
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Minimalist dancer standing completely still in sharp spotlight while shadow dances solo)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Stark sunlit Mediterranean plaster wall and limestone floor)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Poetic silhouette divergence effect on sunlit plaster wall)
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
Dancer stands motionless facing sunlit plaster wall with arms relaxed.

Scene 2 (7–15s):
Duration: 8 seconds.
Their crisp dark wall shadow suddenly lifts its arms and leaps gracefully across plaster.

## Main Production Prompt

### A. Video Objective
Create poetic music videos, mental-health metaphors, and viral visual hooks.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Minimalist dancer standing completely still in sharp spotlight while shadow dances solo. Poetic silhouette divergence effect on sunlit plaster wall.

### D. Environment, Physical Geography & Prop Continuity
Stark sunlit Mediterranean plaster wall and limestone floor. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Locked 35mm wide-angle shot holding both still body and animated wall shadow

### F. Lighting
Hard low-angle afternoon sun casting razor-sharp black silhouette onto warm plaster

### G. Motion, Physics & Action Timing
Dancer stands motionless facing sunlit plaster wall with arms relaxed. Their crisp dark wall shadow suddenly lifts its arms and leaps gracefully across plaster.

### H. Audio
Quiet sunlit courtyard wind, soft rhythmic finger snap, warm solo violin note.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
flickering blurry shadow edges, body twitching unintentionally, warped wall texture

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

- Inspired by Minimalist shadow-divergence shorts observed on TikTok and Vimeo, 2026-03. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
