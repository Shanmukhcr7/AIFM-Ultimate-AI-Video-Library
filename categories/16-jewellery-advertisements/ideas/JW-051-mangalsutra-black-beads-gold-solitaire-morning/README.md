# JW-051: The Modern Minimalist Diamond Mangalsutra Gold Drape

Category: Jewellery Advertisements
Subcategory: Heritage & Gold Craft
Concept ID: JW-051
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Modern Indian brides and daily fine-jewelry buyers aged 22–48
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit apartment balcony (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` adjusts a modern minimalist 18K gold-and-diamond mangalsutra (`@PRODUCT_REFERENCE`) resting softly over ivory linen.

## Visual Hook

Delicate black onyx beads and three crisp bezel diamonds settle lightly over ivory linen—blending tradition with daily minimalism.

## Creative Objective

Showcase modern everyday wearability of contemporary mangalsutras.

## Why This Concept Works

Minimalist daily-wear diamond mangalsutras are India's fastest-growing fine segment.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Woman (`@PERSON_REFERENCE`) wearing crisp ivory linen kurta gently adjusting a delicate gold pendant at collarbone
- `@PRODUCT_REFERENCE` (required): Modern minimalist 18K gold mangalsutra (`@PRODUCT_REFERENCE`) with spaced glossy black onyx beads and trio of bezel diamonds
- `@LOCATION_REFERENCE` (required): Sunlit minimalist warm plaster apartment balcony (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing crisp ivory linen kurta gently adjusting a delicate gold pendant at collarbone)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist warm plaster apartment balcony (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Modern minimalist 18K gold mangalsutra (`@PRODUCT_REFERENCE`) with spaced glossy black onyx beads and trio of bezel diamonds)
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
0–4s: Tight 85mm close-up of spaced black onyx beads and crisp bezel diamonds (`@PRODUCT_REFERENCE`).

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, fingertips nudge pendant centered cleanly above ivory linen collar.

## Main Production Prompt

### A. Video Objective
Showcase modern everyday wearability of contemporary mangalsutras.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing crisp ivory linen kurta gently adjusting a delicate gold pendant at collarbone. Modern minimalist 18K gold mangalsutra (`@PRODUCT_REFERENCE`) with spaced glossy black onyx beads and trio of bezel diamonds.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist warm plaster apartment balcony (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm shallow-DOF prime at collarbone height, 24fps.

### F. Lighting
Warm 4500K morning sunbeams gleaming off bezel diamonds and black onyx beads.

### G. Motion, Physics & Action Timing
0–4s: Tight 85mm close-up of spaced black onyx beads and crisp bezel diamonds (`@PRODUCT_REFERENCE`). 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, fingertips nudge pendant centered cleanly above ivory linen collar.

### H. Audio
Hushed serene morning breeze and subtle linen rustle. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid chunky garish plastic costume chains, tarnished fake gold, extra fingers, or distorted hands.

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

- Inspired by 2026 Indian modern minimalist diamond mangalsutra Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
