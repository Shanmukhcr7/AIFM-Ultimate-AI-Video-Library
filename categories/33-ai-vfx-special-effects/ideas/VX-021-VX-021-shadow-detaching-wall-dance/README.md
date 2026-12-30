# VX-021: Independent Shadow Dancing Alone

Category: AI VFX and Special Effects
Subcategory: Surreal Practical VFX
Concept ID: VX-021
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Creative dancers, Peter-Pan-inspired VFX editors
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Clever clean shadow-separation VFX celebrating timeless visual comedy.

## Visual Hook

While the person stands completely frozen with hands in pockets, their wall shadow busts a moonwalk.

## Creative Objective

Teach razor-clean independent wall shadow motion contrasted against still real body.

## Why This Concept Works

Misbehaving-shadow illusions feel clever, clean, and charming.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Still dancer (@PERSON_REFERENCE) standing hands-in-pockets calmly beside sunlit plaster wall.
- `@PRODUCT_REFERENCE` (required): Crisp dark cast shadow on wall breaking free to perform energetic solo moonwalk.
- `@LOCATION_REFERENCE` (required): Minimalist sunlit warm afternoon brick/plaster alley wall.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Still dancer (@PERSON_REFERENCE) standing hands-in-pockets calmly beside sunlit plaster wall.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit warm afternoon brick/plaster alley wall.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp dark cast shadow on wall breaking free to perform energetic solo moonwalk.)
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
Dancer leans casually hands-in-pockets completely still beside sunlit plaster wall.

Scene 2 (5–10s):
Duration: 5 seconds.
Wall shadow tips an imaginary hat, slides smoothly sideways in sharp moonwalk, and snaps back still.

## Main Production Prompt

### A. Video Objective
Teach razor-clean independent wall shadow motion contrasted against still real body.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Still dancer (@PERSON_REFERENCE) standing hands-in-pockets calmly beside sunlit plaster wall.. Crisp dark cast shadow on wall breaking free to perform energetic solo moonwalk..

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit warm afternoon brick/plaster alley wall.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm steady side-angle framing still person and crisp sunlit wall shadow together.

### F. Lighting
Hard late-afternoon sunlight casting razor-sharp dark silhouette cleanly onto pale wall.

### G. Motion, Physics & Action Timing
Dancer leans casually hands-in-pockets completely still beside sunlit plaster wall. Wall shadow tips an imaginary hat, slides smoothly sideways in sharp moonwalk, and snaps back still.

### H. Audio
Playful upbeat funk bassline, crisp sneaker slide sound matching shadow motion.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
scary demonic shadow monster grabbing person, blurry faint shadow, extra arms, watermark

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

- Inspired by Inspired by independent-shadow dance VFX TikToks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
