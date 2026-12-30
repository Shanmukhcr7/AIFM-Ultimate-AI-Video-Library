# CS-058: Empty Backyard Bowl Skateboarder Sunset Carve

Category: Cinematic Storytelling
Subcategory: Youth & Kinetic Drama
Concept ID: CS-058
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Indie youth cinema & skate culture fans
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture effortless youth kinetic freedom in warm nostalgic 16mm-style sunset light.

## Visual Hook

Urethane wheels roaring up curved concrete lip into blinding golden sunset halo.

## Creative Objective

Teach low-angle wide fisheye-adjacent tracking and golden rim flare control.

## Why This Concept Works

Empty-pool sunset carving radiates timeless indie youth nostalgia.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A focused 19-year-old skater in faded tee carving smoothly up the curved concrete lip at sunset.
- `@PRODUCT_REFERENCE` (required): Worn maple skateboard with urethane wheels humming across smooth white concrete.
- `@LOCATION_REFERENCE` (required): Sun-bleached empty vintage concrete swimming pool bowl bathed in golden California sunset.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A focused 19-year-old skater in faded tee carving smoothly up the curved concrete lip at sunset.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sun-bleached empty vintage concrete swimming pool bowl bathed in golden California sunset.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Worn maple skateboard with urethane wheels humming across smooth white concrete.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
Skater drops smoothly down curved concrete pool wall, gaining clean carving speed.

Scene 2 (5–10s):
Duration: 5 seconds.
Wheels kick smoothly near pool coping edge in golden sunset silhouette before carving back down.

## Main Production Prompt

### A. Video Objective
Teach low-angle wide fisheye-adjacent tracking and golden rim flare control.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A focused 19-year-old skater in faded tee carving smoothly up the curved concrete lip at sunset.. Worn maple skateboard with urethane wheels humming across smooth white concrete..

### D. Environment, Physical Geography & Prop Continuity
Sun-bleached empty vintage concrete swimming pool bowl bathed in golden California sunset.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 24mm gimbal carve sweeping smoothly along concrete pool curve behind skater.

### F. Lighting
Warm low sunset sun hitting concrete coping edge with soft golden flare.

### G. Motion, Physics & Action Timing
Skater drops smoothly down curved concrete pool wall, gaining clean carving speed. Wheels kick smoothly near pool coping edge in golden sunset silhouette before carving back down.

### H. Audio
Crisp urethane wheel roar on smooth concrete, wooden tail scrape, warm evening breeze.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
broken flying skateboard, distorted legs, flickering concrete texture, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 5s / 5s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by indie youth skate cinema reels on Instagram & Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
