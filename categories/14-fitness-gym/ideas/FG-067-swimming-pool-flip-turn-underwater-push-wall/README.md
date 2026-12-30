# FG-067: The Lap Pool Underwater Tucked Flip-Turn & Wall Push

Category: Fitness and Gym Promotions
Subcategory: Running & Endurance
Concept ID: FG-067
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Masters swimmers and triathletes aged 20–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Underwater inside a sunlit lap pool (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` executes a crisp tucked flip-turn and explodes off the tiled wall (`@PRODUCT_REFERENCE`) in tight streamline.

## Visual Hook

Tight tucked somersault spins underwater—planting both feet cleanly against tiled wall before exploding into sleek streamline.

## Creative Objective

Showcase technical swim efficiency and pristine aquatic club water.

## Why This Concept Works

Underwater flip-turns bursting with silver bubbles look sleek and mesmerizing.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Swimmer (`@PERSON_REFERENCE`) wearing sleek black jammers, cap, and goggles
- `@PRODUCT_REFERENCE` (required): Crisp blue-and-white tiled pool turn wall (`@PRODUCT_REFERENCE`) catching both planted feet before explosive push-off
- `@LOCATION_REFERENCE` (required): Crystal-clear sunlit indoor lap pool (`@LOCATION_REFERENCE`) filled with shimmering turquoise water
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Swimmer (`@PERSON_REFERENCE`) wearing sleek black jammers, cap, and goggles)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crystal-clear sunlit indoor lap pool (`@LOCATION_REFERENCE`) filled with shimmering turquoise water)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp blue-and-white tiled pool turn wall (`@PRODUCT_REFERENCE`) catching both planted feet before explosive push-off)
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
0–4s: Smooth 24mm underwater view as `@PERSON_REFERENCE` tucks cleanly and plants feet onto `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, swimmer drives powerfully off wall into arrow-straight streamline glide.

## Main Production Prompt

### A. Video Objective
Showcase technical swim efficiency and pristine aquatic club water.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Swimmer (`@PERSON_REFERENCE`) wearing sleek black jammers, cap, and goggles. Crisp blue-and-white tiled pool turn wall (`@PRODUCT_REFERENCE`) catching both planted feet before explosive push-off.

### D. Environment, Physical Geography & Prop Continuity
Crystal-clear sunlit indoor lap pool (`@LOCATION_REFERENCE`) filled with shimmering turquoise water. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide underwater-housing glide tracking smoothly off tiled turn wall, 24fps.

### F. Lighting
Bright 5200K sunlit pool caustics dancing across swimmer and silver bubbles.

### G. Motion, Physics & Action Timing
0–4s: Smooth 24mm underwater view as `@PERSON_REFERENCE` tucks cleanly and plants feet onto `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, swimmer drives powerfully off wall into arrow-straight streamline glide.

### H. Audio
Crisp muffled underwater kick burst and trailing silver bubble roar. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid murky green algae water, flailing awkward limbs, extra feet, or distorted goggles.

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

- Inspired by 2026 underwater pool flip-turn streamline Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
