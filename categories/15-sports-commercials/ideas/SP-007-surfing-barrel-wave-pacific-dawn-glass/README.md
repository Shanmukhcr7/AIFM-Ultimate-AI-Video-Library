# SP-007: The Dawn Glassy Ocean Wave Tube-Ride Carve

Category: Sports Commercials
Subcategory: Board, Surf & Extreme Sports
Concept ID: SP-007
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Surfers and coastal action-sport buyers aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a glassy sunrise reef break (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` crouches low atop a white surfboard (`@PRODUCT_REFERENCE`), trailing fingertips along the spinning emerald barrel wall.

## Visual Hook

Fingertips trail lightly across a spinning translucent emerald water wall—gliding deep inside a glassy sunrise ocean barrel.

## Creative Objective

Capture pure ocean flow state and backlit water translucency.

## Why This Concept Works

Inside-the-barrel dawn views remain action sports' ultimate dream visual.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Surfer (`@PERSON_REFERENCE`) wearing sleek black short-sleeve wetsuit crouching low with trailing hand brushing water wall
- `@PRODUCT_REFERENCE` (required): Hand-shaped matte-white twin-fin surfboard (`@PRODUCT_REFERENCE`) carving cleanly inside a translucent emerald ocean barrel
- `@LOCATION_REFERENCE` (required): Glassy sunrise reef break wave (`@LOCATION_REFERENCE`) glowing translucent jade-gold
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Surfer (`@PERSON_REFERENCE`) wearing sleek black short-sleeve wetsuit crouching low with trailing hand brushing water wall)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Glassy sunrise reef break wave (`@LOCATION_REFERENCE`) glowing translucent jade-gold)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-shaped matte-white twin-fin surfboard (`@PRODUCT_REFERENCE`) carving cleanly inside a translucent emerald ocean barrel)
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
0–4s: Smooth 24mm water-level glide tracking `@PERSON_REFERENCE` setting high rail line on `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, curling emerald lip pitches cleanly overhead framing golden sunrise exit.

## Main Production Prompt

### A. Video Objective
Capture pure ocean flow state and backlit water translucency.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Surfer (`@PERSON_REFERENCE`) wearing sleek black short-sleeve wetsuit crouching low with trailing hand brushing water wall. Hand-shaped matte-white twin-fin surfboard (`@PRODUCT_REFERENCE`) carving cleanly inside a translucent emerald ocean barrel.

### D. Environment, Physical Geography & Prop Continuity
Glassy sunrise reef break wave (`@LOCATION_REFERENCE`) glowing translucent jade-gold. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide water-housing smooth glide inside pitching wave lip, 24fps.

### F. Lighting
Warm 4200K morning sun glowing brilliantly through translucent jade-emerald wave wall.

### G. Motion, Physics & Action Timing
0–4s: Smooth 24mm water-level glide tracking `@PERSON_REFERENCE` setting high rail line on `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, curling emerald lip pitches cleanly overhead framing golden sunrise exit.

### H. Audio
Deep roaring hollow wave lip hiss and smooth surfboard rail water rush. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid murky brown swamp wave, falling wipeout crash, detached broken board, or distorted anatomy.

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

- Inspired by 2026 dawn glass ocean barrel surf commercials. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
