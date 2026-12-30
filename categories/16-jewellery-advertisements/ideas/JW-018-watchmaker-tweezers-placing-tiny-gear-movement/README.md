# JW-018: The Watchmaker Brass Tweezers Micro-Gear Placement

Category: Jewellery Advertisements
Subcategory: Luxury Watches & Horology
Concept ID: JW-018
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Horology lovers and mechanical craft audiences aged 24–65
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a green-mat Swiss watchmaker bench (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steadies brass tweezers to lower a tiny escape wheel (`@PRODUCT_REFERENCE`) cleanly onto a ruby pivot.

## Visual Hook

Anti-magnetic brass tweezers steady a two-millimeter escape wheel—dropping it cleanly onto a microscopic ruby jewel pivot.

## Creative Objective

Showcase obsessive microscopic mechanical precision.

## Why This Concept Works

Micro-watchmaking tweezers placements hypnotize viewers with steady-hand tension.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Watchmaker's gloved fingertips (`@PERSON_REFERENCE`) steadying anti-magnetic brass tweezers
- `@PRODUCT_REFERENCE` (required): Tiny mirror-polished steel watch escape wheel (`@PRODUCT_REFERENCE`) lowered cleanly onto microscopic ruby pivot inside open movement
- `@LOCATION_REFERENCE` (required): Clean green-mat Swiss watchmaker bench (`@LOCATION_REFERENCE`) under crisp macro ring light
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Watchmaker's gloved fingertips (`@PERSON_REFERENCE`) steadying anti-magnetic brass tweezers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean green-mat Swiss watchmaker bench (`@LOCATION_REFERENCE`) under crisp macro ring light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tiny mirror-polished steel watch escape wheel (`@PRODUCT_REFERENCE`) lowered cleanly onto microscopic ruby pivot inside open movement)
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
0–4s: Tight 100mm macro view of exposed brass-and-steel movement plates (`@LOCATION_REFERENCE`).

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, tweezers lower `@PRODUCT_REFERENCE` steadily into exact jewel seat and release.

## Main Production Prompt

### A. Video Objective
Showcase obsessive microscopic mechanical precision.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Watchmaker's gloved fingertips (`@PERSON_REFERENCE`) steadying anti-magnetic brass tweezers. Tiny mirror-polished steel watch escape wheel (`@PRODUCT_REFERENCE`) lowered cleanly onto microscopic ruby pivot inside open movement.

### D. Environment, Physical Geography & Prop Continuity
Clean green-mat Swiss watchmaker bench (`@LOCATION_REFERENCE`) under crisp macro ring light. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
100mm macro prime locked straight over exposed mechanical movement, 24fps.

### F. Lighting
Bright crisp 5200K ring-lamp light gleaming off chamfered steel teeth and pink ruby jewels.

### G. Motion, Physics & Action Timing
0–4s: Tight 100mm macro view of exposed brass-and-steel movement plates (`@LOCATION_REFERENCE`). 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, tweezers lower `@PRODUCT_REFERENCE` steadily into exact jewel seat and release.

### H. Audio
Whisper-quiet tiny steel-on-ruby click in serene silent atelier. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid shaking trembling hands, dropped scattered screws, garbled dials, or distorted fingers.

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

- Inspired by 2026 Swiss watchmaker micro-gear tweezers TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
