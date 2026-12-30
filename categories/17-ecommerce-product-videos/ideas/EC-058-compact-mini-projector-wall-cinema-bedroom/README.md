# EC-058: The Soda-Can-Sized Portable Cinema Projector Wall

Category: E-commerce Product Videos
Subcategory: Home & Lifestyle Appliances
Concept ID: EC-058
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Apartment renters, travelers, and cozy homebuyers aged 20–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a cozy dim apartment bedroom (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sets a cylindrical mini projector (`@PRODUCT_REFERENCE`) onto oak, casting a crisp auto-focused warm glow across blank plaster.

## Visual Hook

Smaller than a coffee thermos—set it on any nightstand and auto-focus turns a blank bedroom wall into an 80-inch cinema.

## Creative Objective

Show effortless space-free home cinema setup.

## Why This Concept Works

Portable auto-focus bedroom projectors remain top apartment impulse buys.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Hand (`@PERSON_REFERENCE`) setting a sleek matte-charcoal cylindrical mini projector gently onto a wooden bedside stool
- `@PRODUCT_REFERENCE` (required): Soda-can-sized matte-charcoal smart mini projector (`@PRODUCT_REFERENCE`) casting a crisp wide auto-focused warm cinema glow onto blank plaster wall
- `@LOCATION_REFERENCE` (required): Cozy dimly lit minimalist apartment bedroom (`@LOCATION_REFERENCE`) at evening
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) setting a sleek matte-charcoal cylindrical mini projector gently onto a wooden bedside stool)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cozy dimly lit minimalist apartment bedroom (`@LOCATION_REFERENCE`) at evening)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Soda-can-sized matte-charcoal smart mini projector (`@PRODUCT_REFERENCE`) casting a crisp wide auto-focused warm cinema glow onto blank plaster wall)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Tight 28mm close-up as `@PERSON_REFERENCE` sets sleek matte-charcoal `@PRODUCT_REFERENCE` onto oak stool.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, lens auto-focuses sharply projecting crisp warm scenic horizon across blank plaster wall.

## Main Production Prompt

### A. Video Objective
Show effortless space-free home cinema setup.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) setting a sleek matte-charcoal cylindrical mini projector gently onto a wooden bedside stool. Soda-can-sized matte-charcoal smart mini projector (`@PRODUCT_REFERENCE`) casting a crisp wide auto-focused warm cinema glow onto blank plaster wall.

### D. Environment, Physical Geography & Prop Continuity
Cozy dimly lit minimalist apartment bedroom (`@LOCATION_REFERENCE`) at evening. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
28mm wide prime tracking gently from mini projector lens toward lit plaster wall, 24fps.

### F. Lighting
Dim 5800K evening apartment ambiance lit softly by warm 3800K projector beam.

### G. Motion, Physics & Action Timing
0–4s: Tight 28mm close-up as `@PERSON_REFERENCE` sets sleek matte-charcoal `@PRODUCT_REFERENCE` onto oak stool. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, lens auto-focuses sharply projecting crisp warm scenic horizon across blank plaster wall.

### H. Audio
Soft delicate optical lens auto-focus whirr in quiet cozy evening room. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid blinding messy tangled HDMI cables, garbled gibberish subtitle text on wall, extra fingers, or flickering wall.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by 2026 portable mini bedroom cinema projector TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
