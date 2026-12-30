# EH-011: Midnight Ward Nurse Quiet Hand-Hold Comfort

Category: Emotional and Heart-Touching Stories
Subcategory: Compassion & Caregiving
Concept ID: EH-011
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Healthcare & empathy audiences
Recommended Platform: Instagram Reels, LinkedIn, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Honor quiet unseen bedside compassion of nurses worldwide.

## Visual Hook

At 3 AM when fear feels loudest, one quiet steady hand holding yours until sleep returns.

## Creative Objective

Teach tender close hand-clasping lighting and serene night-ward mood.

## Why This Concept Works

Quiet bedside humanity honors healthcare workers far better than hero banners.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A gentle night-shift nurse in teal scrubs sitting quietly beside an elderly patient's bed holding her hand.
- `@PRODUCT_REFERENCE` (required): Warm softly dimmed bedside table lamp and crisp cotton blanket.
- `@LOCATION_REFERENCE` (required): Quiet serene hospital room at 3 AM bathed in soft amber night-light.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A gentle night-shift nurse in teal scrubs sitting quietly beside an elderly patient's bed holding her hand.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet serene hospital room at 3 AM bathed in soft amber night-light.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm softly dimmed bedside table lamp and crisp cotton blanket.)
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
Elderly hand rests restlessly atop crisp white sheet in quiet night room.

Scene 2 (5–10s):
Duration: 5 seconds.
Nurse's warm steady hands clasp hers gently; elderly shoulders relax smoothly into peaceful rest.

## Main Production Prompt

### A. Video Objective
Teach tender close hand-clasping lighting and serene night-ward mood.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A gentle night-shift nurse in teal scrubs sitting quietly beside an elderly patient's bed holding her hand.. Warm softly dimmed bedside table lamp and crisp cotton blanket..

### D. Environment, Physical Geography & Prop Continuity
Quiet serene hospital room at 3 AM bathed in soft amber night-light.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 65mm push-in toward clasped hands warming gently beneath bedside lamp.

### F. Lighting
Warm 2400K bedside lamp glow against calm deep blue hospital window night.

### G. Motion, Physics & Action Timing
Elderly hand rests restlessly atop crisp white sheet in quiet night room. Nurse's warm steady hands clasp hers gently; elderly shoulders relax smoothly into peaceful rest.

### H. Audio
Soft rhythmic hospital stillness, quiet gentle exhale.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
scary flashing red alarms, distorted hands, extra fingers, watermark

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

- Inspired by Inspired by nursing compassion tributes on LinkedIn & YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
