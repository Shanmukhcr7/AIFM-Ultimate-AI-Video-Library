# CE-086: Confident City Pigeon Walking Straight Into Shop Door

Category: Comedy and Entertainment
Subcategory: Urban Wildlife Comedy
Concept ID: CE-086
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: City dwellers, meme & comedy viewers
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate fearless urban wildlife comedy in 8 crisp seconds.

## Visual Hook

Motion-sensor glass doors sliding respectfully open for a plump pigeon strutting straight toward the snack aisle.

## Creative Objective

Teach automatic sliding door opening smoothly for tiny strutting bird.

## Why This Concept Works

Pigeons triggering automatic shop doors like paying customers always crack viewers up.

## Required References

- `@PERSON_REFERENCE` (optional/talent): An amused corner-store cashier leaning over counter blinking in disbelief as a plump pigeon struts casually inside.
- `@PRODUCT_REFERENCE` (required): Sliding glass convenience store door opening politely for tiny strutting pigeon.
- `@LOCATION_REFERENCE` (required): Bright neighborhood corner bodega/grocery entrance.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — An amused corner-store cashier leaning over counter blinking in disbelief as a plump pigeon struts casually inside.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright neighborhood corner bodega/grocery entrance.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sliding glass convenience store door opening politely for tiny strutting pigeon.)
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
Plump city pigeon walks purposefully up to automatic glass shop door triggering sensor.

Scene 2 (4–8s):
Duration: 4 seconds.
Glass doors glide politely open; pigeon struts boldly inside past stunned cashier straight toward chip rack.

## Main Production Prompt

### A. Video Objective
Teach automatic sliding door opening smoothly for tiny strutting bird.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
An amused corner-store cashier leaning over counter blinking in disbelief as a plump pigeon struts casually inside.. Sliding glass convenience store door opening politely for tiny strutting pigeon..

### D. Environment, Physical Geography & Prop Continuity
Bright neighborhood corner bodega/grocery entrance.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low floor-level 35mm push-in behind strutting pigeon entering glowing brightly lit store.

### F. Lighting
Bright cool convenience store interior light spilling onto twilight sidewalk.

### G. Motion, Physics & Action Timing
Plump city pigeon walks purposefully up to automatic glass shop door triggering sensor. Glass doors glide politely open; pigeon struts boldly inside past stunned cashier straight toward chip rack.

### H. Audio
Cheerful convenience store *DING-DONG!* chime + tiny confident pigeon coos.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
mutated two-headed bird, smashed glass, distorted cashier, watermark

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

- Inspired by Inspired by viral pigeon-shopping city clips on TikTok (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
