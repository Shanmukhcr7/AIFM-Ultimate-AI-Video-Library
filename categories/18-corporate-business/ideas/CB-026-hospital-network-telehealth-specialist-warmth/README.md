# CB-026: Hospital Network Telehealth Specialist Warmth

Category: Corporate and Business Promotions
Subcategory: Healthcare Network
Concept ID: CB-026
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + Reference-to-Video
Target Audience: Patients, corporate health benefit buyers
Recommended Platform: LinkedIn, YouTube, Instagram
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Humanize enterprise healthcare technology by centering clinical warmth and unhurried listening.

## Visual Hook

Natural warm eye contact through a crisp clinic monitor transitioning into the doctor's calm sunlit room.

## Creative Objective

Build trust in corporate health networks and digital clinic platforms.

## Why This Concept Works

Warm sage tones and calm eye contact reduce patient anxiety immediately.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A compassionate 39-year-old physician in a tailored white coat over navy scrubs, gentle reassuring smile.
- `@PRODUCT_REFERENCE` (required): Clean matte tablet display and subtle wireless stethoscope resting on an oak desk.
- `@LOCATION_REFERENCE` (required): Warm sunlit modern clinic consultation room with soft sage acoustic walls and indoor greenery.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A compassionate 39-year-old physician in a tailored white coat over navy scrubs, gentle reassuring smile.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit modern clinic consultation room with soft sage acoustic walls and indoor greenery.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean matte tablet display and subtle wireless stethoscope resting on an oak desk.)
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
Physician listens attentively to a tablet consultation, nodding gently with warm reassuring posture.

Scene 2 (7–15s):
Duration: 8 seconds.
Physician jots a brief note and looks up warmly toward camera as sunlit leaves sway softly behind glass.

## Main Production Prompt

### A. Video Objective
Build trust in corporate health networks and digital clinic platforms.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A compassionate 39-year-old physician in a tailored white coat over navy scrubs, gentle reassuring smile.. Clean matte tablet display and subtle wireless stethoscope resting on an oak desk..

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit modern clinic consultation room with soft sage acoustic walls and indoor greenery.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Gentle 50mm dolly-in toward the physician seated at a clean oak desk, soft shallow depth of field.

### F. Lighting
Soft warm daylight from side window, gentle fill bounce, natural flattering skin tones.

### G. Motion, Physics & Action Timing
Physician listens attentively to a tablet consultation, nodding gently with warm reassuring posture. Physician jots a brief note and looks up warmly toward camera as sunlit leaves sway softly behind glass.

### H. Audio
Calm quiet clinic room tone, soft stylus tap, gentle reassuring breath.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
plastic uncanny skin, distorted stethoscope, scary cold hospital glare, extra fingers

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

- Inspired by Inspired by modern health-tech enterprise campaigns on YouTube (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
