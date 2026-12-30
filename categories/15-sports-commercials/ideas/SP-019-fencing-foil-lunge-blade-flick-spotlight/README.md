# SP-019: The Indoor Piste Sabre Lunge & Metallic Blade Spark

Category: Sports Commercials
Subcategory: Precision & Target Sports
Concept ID: SP-019
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Olympic sport fans and precision apparel buyers aged 18–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a dark aluminum fencing piste (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` explodes from poised en-garde into a razor-deep lunge whipping steel blade (`@PRODUCT_REFERENCE`) forward.

## Visual Hook

Beneath dramatic overhead piste light, white-clad lightning explodes forward into a razor-deep sabre lunge.

## Creative Objective

Highlight razor-sharp speed, elegance, and combat precision.

## Why This Concept Works

Crisp white fencing kits under dark spotlights look striking and editorial.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Fencer (`@PERSON_REFERENCE`) wearing crisp white Kevlar jacket, metallic mask, and glove lunging sharply
- `@PRODUCT_REFERENCE` (required): Slender flexible steel fencing blade (`@PRODUCT_REFERENCE`) whipping cleanly forward into deep lunge extension
- `@LOCATION_REFERENCE` (required): Dark dramatic aluminum fencing piste (`@LOCATION_REFERENCE`) under overhead spotlight
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Fencer (`@PERSON_REFERENCE`) wearing crisp white Kevlar jacket, metallic mask, and glove lunging sharply)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark dramatic aluminum fencing piste (`@LOCATION_REFERENCE`) under overhead spotlight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slender flexible steel fencing blade (`@PRODUCT_REFERENCE`) whipping cleanly forward into deep lunge extension)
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
0–4s: Smooth 50mm side view of coiled en-garde stance gleaming in white Kevlar.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, front foot snaps forward into deep low lunge extending `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Highlight razor-sharp speed, elegance, and combat precision.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Fencer (`@PERSON_REFERENCE`) wearing crisp white Kevlar jacket, metallic mask, and glove lunging sharply. Slender flexible steel fencing blade (`@PRODUCT_REFERENCE`) whipping cleanly forward into deep lunge extension.

### D. Environment, Physical Geography & Prop Continuity
Dark dramatic aluminum fencing piste (`@LOCATION_REFERENCE`) under overhead spotlight. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime tracking laterally along aluminum piste with explosive lunge, 24fps.

### F. Lighting
Dramatic 5000K overhead piste spotlight cutting cleanly into dark background.

### G. Motion, Physics & Action Timing
0–4s: Smooth 50mm side view of coiled en-garde stance gleaming in white Kevlar. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, front foot snaps forward into deep low lunge extending `@PRODUCT_REFERENCE`.

### H. Audio
Crisp athletic shoe squeak on aluminum piste, sharp steel blade air whistle, and exhale. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid bent rubbery noodle sword, clumsy tripping fall, extra arms, or distorted mask mesh.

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

- Inspired by 2026 editorial Olympic fencing lunge Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
