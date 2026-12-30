# DR-089: Personalized Archive Library Narrator

Category: Documentary and Real-World Stories
Subcategory: Personalized Documentary
Concept ID: DR-089
Duration: 20 seconds
Difficulty: Advanced
Format: Reference-to-Video
Target Audience: History YouTubers, essayists, AIFM students
Recommended Platform: YouTube / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Personalized history-documentary presenter shot anchoring @PERSON_REFERENCE inside a classic archive.

## Visual Hook

@PERSON_REFERENCE closes an ancient ledger in a quiet archive and reveals the hidden history.

## Creative Objective

Teach authoritative calm documentary host posture and accurate @VOICE_REFERENCE lip-sync.

## Why This Concept Works

History & mystery essayists thrive on atmospheric archive stand-ups.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator likeness (@PERSON_REFERENCE) standing calmly beside tall wooden archive stacks speaking straight to camera.
- `@PRODUCT_REFERENCE` (required): Open leather-bound historical ledger (@PRODUCT_REFERENCE) held lightly in one hand.
- `@LOCATION_REFERENCE` (required): Atmospheric historic timber archive library (@LOCATION_REFERENCE) lit by warm green reading lamps.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator likeness (@PERSON_REFERENCE) standing calmly beside tall wooden archive stacks speaking straight to camera.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Atmospheric historic timber archive library (@LOCATION_REFERENCE) lit by warm green reading lamps.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Open leather-bound historical ledger (@PRODUCT_REFERENCE) held lightly in one hand.)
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
@PERSON_REFERENCE inspects open aged ledger briefly under warm archive lamp.

Scene 2 (10–20s):
Duration: 10 seconds.
Looks up sharply into camera delivering intriguing @VOICE_REFERENCE historical hook with steady poise.

## Main Production Prompt

### A. Video Objective
Teach authoritative calm documentary host posture and accurate @VOICE_REFERENCE lip-sync.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator likeness (@PERSON_REFERENCE) standing calmly beside tall wooden archive stacks speaking straight to camera.. Open leather-bound historical ledger (@PRODUCT_REFERENCE) held lightly in one hand..

### D. Environment, Physical Geography & Prop Continuity
Atmospheric historic timber archive library (@LOCATION_REFERENCE) lit by warm green reading lamps.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm slow dignified dolly push tightening smoothly onto @PERSON_REFERENCE.

### F. Lighting
Warm 2700K emerald banker's lamps balanced by soft cool skylight fill from above.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE inspects open aged ledger briefly under warm archive lamp. Looks up sharply into camera delivering intriguing @VOICE_REFERENCE historical hook with steady poise.

### H. Audio
Soft aged paper turn, quiet resonant library stillness, authoritative @VOICE_REFERENCE narration.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
identity drift on @PERSON_REFERENCE, garbled giant ledger text, robotic blinking, watermark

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

- Inspired by AIFM personalized history-narrator workflow (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
