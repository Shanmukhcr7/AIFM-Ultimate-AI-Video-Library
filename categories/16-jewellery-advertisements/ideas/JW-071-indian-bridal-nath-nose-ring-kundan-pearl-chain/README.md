# JW-071: The Heritage Pearl-Chain Bridal Nath & Gold Profile

Category: Jewellery Advertisements
Subcategory: Heritage & Gold Craft
Concept ID: JW-071
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: North Indian bridal shoppers and heritage stylists aged 20–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sunlit sandstone palace courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` turns her profile calmly into golden light, gleaming with a delicate kundan bridal nath and triple pearl chain (`@PRODUCT_REFERENCE`).

## Visual Hook

Triple seed-pearl chains sweep gracefully across the cheek—anchoring a delicate 22K gold kundan-emerald bridal nath.

## Creative Objective

Celebrate regal bridal profile grace and delicate pearl craftsmanship.

## Why This Concept Works

Golden-hour bridal profiles with delicate pearl-chain naths feel timeless.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Bride (`@PERSON_REFERENCE`) wearing crimson embroidered silk dupatta turning serene profile in golden morning light
- `@PRODUCT_REFERENCE` (required): Delicate 22K gold kundan-and-emerald bridal nath nose ring (`@PRODUCT_REFERENCE`) looped cleanly to hair with triple seed-pearl chain
- `@LOCATION_REFERENCE` (required): Warm sunlit heritage sandstone palace courtyard (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Bride (`@PERSON_REFERENCE`) wearing crimson embroidered silk dupatta turning serene profile in golden morning light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit heritage sandstone palace courtyard (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Delicate 22K gold kundan-and-emerald bridal nath nose ring (`@PRODUCT_REFERENCE`) looped cleanly to hair with triple seed-pearl chain)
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
0–4s: Tight 85mm close-up of delicate emerald-and-polki `@PRODUCT_REFERENCE` loop.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, serene gentle profile turn catches warm luster along triple seed-pearl chain.

## Main Production Prompt

### A. Video Objective
Celebrate regal bridal profile grace and delicate pearl craftsmanship.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Bride (`@PERSON_REFERENCE`) wearing crimson embroidered silk dupatta turning serene profile in golden morning light. Delicate 22K gold kundan-and-emerald bridal nath nose ring (`@PRODUCT_REFERENCE`) looped cleanly to hair with triple seed-pearl chain.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit heritage sandstone palace courtyard (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm shallow-DOF prime at cheek profile height, 24fps.

### F. Lighting
Warm 4100K morning sunbeams illuminating luminous seed pearls and crimson silk.

### G. Motion, Physics & Action Timing
0–4s: Tight 85mm close-up of delicate emerald-and-polki `@PRODUCT_REFERENCE` loop. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, serene gentle profile turn catches warm luster along triple seed-pearl chain.

### H. Audio
Soft delicate silk veil breeze and hushed morning courtyard stillness. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid giant heavy cartoonish hoop dragging nose, plastic beads, garbled watermarks, or distorted profile.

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

- Inspired by 2026 Indian bridal pearl-chain nath profile Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
