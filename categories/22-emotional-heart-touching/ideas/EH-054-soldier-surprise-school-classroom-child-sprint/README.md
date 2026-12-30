# EH-054: Returning Parent Surprise Classroom Door Hug

Category: Emotional and Heart-Touching Stories
Subcategory: Homecoming & Reunion
Concept ID: EH-054
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Families, military/traveling-parent viewers
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture explosive pure childhood homecoming relief.

## Visual Hook

Pencil dropping onto wooden desk the split-second a child spots their long-away parent at the door.

## Creative Objective

Teach joyful sprint-to-kneeling-embrace continuity.

## Why This Concept Works

Classroom homecoming surprises reliably deliver pure unfiltered joy.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A smiling father in travel uniform kneeling quietly in classroom doorway as his 7-year-old son sprints across room.
- `@PRODUCT_REFERENCE` (required): Small classroom wooden desks and colorful chalkboard.
- `@LOCATION_REFERENCE` (required): Bright cheerful sunlit elementary school classroom.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A smiling father in travel uniform kneeling quietly in classroom doorway as his 7-year-old son sprints across room.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright cheerful sunlit elementary school classroom.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Small classroom wooden desks and colorful chalkboard.)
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
Boy sits drawing quietly until teacher smiles nodding toward open sunlit classroom door.

Scene 2 (7–15s):
Duration: 8 seconds.
Boy spots kneeling father, drops crayon instantly, and leaps joyfully into his tight embrace.

## Main Production Prompt

### A. Video Objective
Teach joyful sprint-to-kneeling-embrace continuity.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A smiling father in travel uniform kneeling quietly in classroom doorway as his 7-year-old son sprints across room.. Small classroom wooden desks and colorful chalkboard..

### D. Environment, Physical Geography & Prop Continuity
Bright cheerful sunlit elementary school classroom.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 35mm gimbal track pivoting from child's stunned desk leap straight into doorway hug.

### F. Lighting
Bright cheerful morning school window sunlight.

### G. Motion, Physics & Action Timing
Boy sits drawing quietly until teacher smiles nodding toward open sunlit classroom door. Boy spots kneeling father, drops crayon instantly, and leaps joyfully into his tight embrace.

### H. Audio
Soft crayon clatter on desk, rapid little sneaker squeaks, happy classroom cheers.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
distorted merged bodies, extra limbs, creepy kids faces, watermark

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

- Inspired by Inspired by classic classroom homecoming reunion shorts on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
