# RS-039: Art Studio Paint Smudge Cheek

Category: Romantic Storytelling
Subcategory: Playful Romance
Concept ID: RS-039
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Creative couples, indie lifestyle brands
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inspecting a half-finished canvas turns playful when one taps a tiny smudge of blue paint onto the other's cheek.

## Visual Hook

A tiny cobalt-blue thumbprint lands playfully on a laughing cheek in sunlit studio air.

## Creative Objective

Teach crisp natural north-window studio lighting and clean paint-touch interaction.

## Why This Concept Works

Creative studio banter feels fresh, tactile, and deeply charismatic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Painter in paint-splattered overalls (@PERSON_REFERENCE) holding wooden palette; partner leaning in playfully.
- `@PRODUCT_REFERENCE` (required): Wooden palette with cobalt blue and cadmium yellow oil paints and large canvas.
- `@LOCATION_REFERENCE` (required): Bright loft artist studio with tall north-facing industrial windows.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Painter in paint-splattered overalls (@PERSON_REFERENCE) holding wooden palette; partner leaning in playfully.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright loft artist studio with tall north-facing industrial windows.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wooden palette with cobalt blue and cadmium yellow oil paints and large canvas.)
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
She steps back studying a large warm abstract canvas while holding a paint-loaded brush.

Scene 2 (7–15s):
Duration: 8 seconds.
He dips one fingertip in sky-blue paint and taps her cheek gently; she gasps laughing and chases his hand.

## Main Production Prompt

### A. Video Objective
Teach crisp natural north-window studio lighting and clean paint-touch interaction.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Painter in paint-splattered overalls (@PERSON_REFERENCE) holding wooden palette; partner leaning in playfully.. Wooden palette with cobalt blue and cadmium yellow oil paints and large canvas..

### D. Environment, Physical Geography & Prop Continuity
Bright loft artist studio with tall north-facing industrial windows.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm medium two-shot beside wooden easel shifting slightly closer on reaction.

### F. Lighting
Soft even north-facing loft window daylight illuminating canvas texture and faces.

### G. Motion, Physics & Action Timing
She steps back studying a large warm abstract canvas while holding a paint-loaded brush. He dips one fingertip in sky-blue paint and taps her cheek gently; she gasps laughing and chases his hand.

### H. Audio
Soft wooden easel creak, cheerful surprised laugh, gentle bristle tap.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
paint melting across whole face, extra paintbrushes growing from fingers, warped easel, watermark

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

- Inspired by Inspired by artist-couple studio reels on Instagram (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
