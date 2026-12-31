# SO-074: Summer Drive-In Neon Shake

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Summer Seasonal
Concept ID: SO-074
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Youth lifestyle, QSR, and beverage brands
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Tap retro summer drive-in nostalgia for evening beverage and casual fashion drops.

## Visual Hook

Coral neon reflects across chrome car hood beside a frosty summer night milkshake.

## Creative Objective

Promote summer QSR desserts, retro capsule apparel, and beverage promos.

## Why This Concept Works

Neon-on-chrome reflections feel cinematic and playfully nostalgic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator leaning on vintage convertible hood sipping a tall vanilla-berry milkshake
- `@PRODUCT_REFERENCE` (required): Tall frosted glass fountain milkshake topped with whipped cream and cherry
- `@LOCATION_REFERENCE` (required): Retro outdoor drive-in cinema lot lit by glowing coral and teal neon sign
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator leaning on vintage convertible hood sipping a tall vanilla-berry milkshake)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Retro outdoor drive-in cinema lot lit by glowing coral and teal neon sign)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tall frosted glass fountain milkshake topped with whipped cream and cherry)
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
Sweating tall milkshake glass sets cleanly beside polished chrome headlight.

Scene 2 (7–15s):
Duration: 8 seconds.
Creator grins casually leaning against the hood under glowing drive-in stars.

## Main Production Prompt

### A. Video Objective
Promote summer QSR desserts, retro capsule apparel, and beverage promos.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator leaning on vintage convertible hood sipping a tall vanilla-berry milkshake. Tall frosted glass fountain milkshake topped with whipped cream and cherry.

### D. Environment, Physical Geography & Prop Continuity
Retro outdoor drive-in cinema lot lit by glowing coral and teal neon sign. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm smooth low dolly curving around polished chrome bumper toward creator

### F. Lighting
Vibrant coral and cyan neon sign reflections balanced by warm cinema screen glow

### G. Motion, Physics & Action Timing
Sweating tall milkshake glass sets cleanly beside polished chrome headlight. Creator grins casually leaning against the hood under glowing drive-in stars.

### H. Audio
Warm distant drive-in cinema audio, crisp ice-straw sip, soft summer cricket chirp.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
melted plastic car grill, warped glass straw, garbled neon letters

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

- Inspired by Retro summer drive-in cinema reels observed on TikTok, 2026-07. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
