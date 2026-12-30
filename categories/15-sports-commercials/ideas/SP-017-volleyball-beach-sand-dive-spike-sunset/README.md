# SP-017: The Golden-Hour Beach Volleyball Sand-Exploding Spike

Category: Sports Commercials
Subcategory: Board, Surf & Extreme Sports
Concept ID: SP-017
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Beach athletes and summer sportswear buyers aged 16–40
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a golden-hour coastal beach court (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` explodes out of soft sand and drives a crisp spike (`@PRODUCT_REFERENCE`) down past taut net tape.

## Visual Hook

Barefoot leap explodes upward out of warm beach sand—hammering white-and-gold leather cleanly down over taut net tape.

## Creative Objective

Capture summer athletic jump power and vibrant coastal energy.

## Why This Concept Works

Leaping sand spikes backlit by golden sunset surf radiate pure summer energy.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Beach player (`@PERSON_REFERENCE`) barefoot wearing dark athletic boardshorts leaping high above net
- `@PRODUCT_REFERENCE` (required): Stitched white-and-gold beach volleyball (`@PRODUCT_REFERENCE`) struck cleanly over taut black net tape
- `@LOCATION_REFERENCE` (required): Sunlit golden coastal beach court (`@LOCATION_REFERENCE`) overlooking sunset ocean waves
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Beach player (`@PERSON_REFERENCE`) barefoot wearing dark athletic boardshorts leaping high above net)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit golden coastal beach court (`@LOCATION_REFERENCE`) overlooking sunset ocean waves)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Stitched white-and-gold beach volleyball (`@PRODUCT_REFERENCE`) struck cleanly over taut black net tape)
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
0–4s: Low 35mm sand-level shot as `@PERSON_REFERENCE` plants barefoot launch in warm sand spraying golden grains.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, player peaks above net snapping palm cleanly through `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Capture summer athletic jump power and vibrant coastal energy.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Beach player (`@PERSON_REFERENCE`) barefoot wearing dark athletic boardshorts leaping high above net. Stitched white-and-gold beach volleyball (`@PRODUCT_REFERENCE`) struck cleanly over taut black net tape.

### D. Environment, Physical Geography & Prop Continuity
Sunlit golden coastal beach court (`@LOCATION_REFERENCE`) overlooking sunset ocean waves. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime angled upward from sand court level toward net tape and sunset sky, 24fps.

### F. Lighting
Warm 3800K golden sunset backlighting flying sand grains and leather ball.

### G. Motion, Physics & Action Timing
0–4s: Low 35mm sand-level shot as `@PERSON_REFERENCE` plants barefoot launch in warm sand spraying golden grains. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, player peaks above net snapping palm cleanly through `@PRODUCT_REFERENCE`.

### H. Audio
Crisp palm-on-leather spike pop, net tape rattle, and gentle ocean surf. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid tangled collapsing net, extra arms, clumsy mid-air freeze, or distorted hands.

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

- Inspired by 2026 golden-hour beach volleyball spike TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
