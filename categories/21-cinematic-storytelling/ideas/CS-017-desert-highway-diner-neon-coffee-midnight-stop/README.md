# CS-017: Midnight Highway Diner Neon Coffee Pour

Category: Cinematic Storytelling
Subcategory: Neo-Noir & Americana
Concept ID: CS-017
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Cinematographers, neo-noir fans
Recommended Platform: YouTube, Vimeo, Instagram
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture classic nocturnal highway stillness and quiet human camaraderie.

## Visual Hook

Hot black coffee swirling in a chipped white mug while cherry-red diner neon hums outside glass.

## Creative Objective

Teach dual-tone neon/fluorescent practical lighting balance.

## Why This Concept Works

2 AM roadside diners are an enduring visual icon of American neo-noir.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A weary night-shift trucker/traveler in worn denim jacket seated alone at a chrome diner counter.
- `@PRODUCT_REFERENCE` (required): Steaming white porcelain mug being topped off from a glass coffee pot.
- `@LOCATION_REFERENCE` (required): Empty retro highway diner at 2 AM bathed in emerald-and-cherry exterior neon light.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A weary night-shift trucker/traveler in worn denim jacket seated alone at a chrome diner counter.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Empty retro highway diner at 2 AM bathed in emerald-and-cherry exterior neon light.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Steaming white porcelain mug being topped off from a glass coffee pot.)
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
Tired waitress pours dark steaming coffee smoothly into a thick white diner mug.

Scene 2 (7–15s):
Duration: 8 seconds.
Traveler wraps cold hands around warm mug, glancing briefly out into dark desert highway headlights.

## Main Production Prompt

### A. Video Objective
Teach dual-tone neon/fluorescent practical lighting balance.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A weary night-shift trucker/traveler in worn denim jacket seated alone at a chrome diner counter.. Steaming white porcelain mug being topped off from a glass coffee pot..

### D. Environment, Physical Geography & Prop Continuity
Empty retro highway diner at 2 AM bathed in emerald-and-cherry exterior neon light.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm lateral slider glide along gleaming chrome counter toward lone traveler.

### F. Lighting
Cool pale overhead counter tube balanced with cherry-red and emerald neon window spill.

### G. Motion, Physics & Action Timing
Tired waitress pours dark steaming coffee smoothly into a thick white diner mug. Traveler wraps cold hands around warm mug, glancing briefly out into dark desert highway headlights.

### H. Audio
Hot coffee pour, faint buzzing neon sign hum, distant passing highway semi whoosh.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
garbled weird diner menu signs, distorted faces, extra fingers, watermark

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

- Inspired by Inspired by nocturnal diner cinema studies on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
