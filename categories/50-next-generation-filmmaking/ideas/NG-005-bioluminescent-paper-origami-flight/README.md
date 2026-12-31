# NG-005: Living Paper Origami Migration

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Hybrid Tactile Animation
Concept ID: NG-005
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Animation directors and luxury paper/craft brands
Recommended Platform: Vimeo / Instagram Reels / Pinterest
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Blend crisp handmade paper grain with impossible organic flight physics.

## Visual Hook

Folded washi paper cranes lift off an oak drafting table with delicate fibrous wingbeats.

## Creative Objective

Showcase poetic brand storytelling and tactile hybrid AI animation.

## Why This Concept Works

Keeping real paper fibers intact while moving organically feels magical and grounded.

## Required References

- `@PRODUCT_REFERENCE` (required): Textured cream handmade washi paper cranes glowing with warm internal filaments
- `@LOCATION_REFERENCE` (required): Dim architectural timber studio filled with floating dust and open skylights
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dim architectural timber studio filled with floating dust and open skylights)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Textured cream handmade washi paper cranes glowing with warm internal filaments)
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
Three motionless folded cranes on an oak table gently flex crisp paper wings.

Scene 2 (7–15s):
Duration: 8 seconds.
They lift cleanly into the dark timber rafters trailing delicate warm golden dust.

## Main Production Prompt

### A. Video Objective
Showcase poetic brand storytelling and tactile hybrid AI animation.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Textured cream handmade washi paper cranes glowing with warm internal filaments.

### D. Environment, Physical Geography & Prop Continuity
Dim architectural timber studio filled with floating dust and open skylights. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm crane follow gliding alongside ascending luminous paper flock

### F. Lighting
Warm internal paper glow contrasting cool indigo twilight studio beams

### G. Motion, Physics & Action Timing
Three motionless folded cranes on an oak table gently flex crisp paper wings. They lift cleanly into the dark timber rafters trailing delicate warm golden dust.

### H. Audio
Crisp dry washi paper fold rustle, soft harmonic wind chime, gentle air flutter.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
plastic smooth wings, melting paper creases, blurry flickering rafters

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

- Inspired by Tactile AI animation hybrid studies observed on Behance and Vimeo, 2026-03. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
