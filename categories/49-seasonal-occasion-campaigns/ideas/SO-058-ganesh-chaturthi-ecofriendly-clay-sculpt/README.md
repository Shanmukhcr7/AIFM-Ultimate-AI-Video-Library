# SO-058: Eco Clay Idol Artisan Hands

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Festival Seasonal Campaigns
Concept ID: SO-058
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Eco-conscious festival buyers and craft brands
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Champion eco-friendly Shadu clay craft with respectful, meditative artisan close-ups.

## Visual Hook

Clay-dusted thumbs smooth delicate lotus petals from pure earthy river clay in morning light.

## Creative Objective

Promote sustainable festival DIY kits, artisan collectives, and eco awareness.

## Why This Concept Works

Eco-conscious artisan craft reels earn massive positive community shares.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Artisan potter's clay-dusted hands gently shaping natural river-clay lotus petals
- `@PRODUCT_REFERENCE` (required): 100% biodegradable river-clay Shadu idol kit with organic seed packet
- `@LOCATION_REFERENCE` (required): Sunlit workshop table covered in damp linen cloth, wooden sculpting ribs, and clay
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Artisan potter's clay-dusted hands gently shaping natural river-clay lotus petals)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit workshop table covered in damp linen cloth, wooden sculpting ribs, and clay)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (100% biodegradable river-clay Shadu idol kit with organic seed packet)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Wooden sculpting tool carves crisp gentle petal grooves into soft gray river clay.

Scene 2 (10–20s):
Duration: 10 seconds.
Artisan places a small packet of tulsi seeds beside the finished natural clay piece.

## Main Production Prompt

### A. Video Objective
Promote sustainable festival DIY kits, artisan collectives, and eco awareness.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Artisan potter's clay-dusted hands gently shaping natural river-clay lotus petals. 100% biodegradable river-clay Shadu idol kit with organic seed packet.

### D. Environment, Physical Geography & Prop Continuity
Sunlit workshop table covered in damp linen cloth, wooden sculpting ribs, and clay. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm macro slow orbit around potter's hands and damp clay lotus base

### F. Lighting
Warm diagonal workshop window sunbeam highlighting moist river-clay texture

### G. Motion, Physics & Action Timing
Wooden sculpting tool carves crisp gentle petal grooves into soft gray river clay. Artisan places a small packet of tulsi seeds beside the finished natural clay piece.

### H. Audio
Soft wet clay scrape, gentle workshop sparrow chirp, calm ambient flute note.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
extra distorted fingers, plastic glossy paint, uncanny facial distortion

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Eco-friendly Shadu clay reels observed on Instagram India, 2025-09. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
