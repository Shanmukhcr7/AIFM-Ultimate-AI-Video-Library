# FG-010: The Open-Air Bamboo Yoga Shala Dawn Breath Flow

Category: Fitness and Gym Promotions
Subcategory: Pilates, Mobility & Recovery
Concept ID: FG-010
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Yoga practitioners and retreat guests aged 20–60
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside an open-air bamboo yoga shala (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flows smoothly across a natural cork mat (`@PRODUCT_REFERENCE`) as golden dawn rays warm the teak floor.

## Visual Hook

Arms sweep gracefully overhead in morning golden sun—flowing smoothly into upward-facing dog inside an open bamboo shala.

## Creative Objective

Sell mindful breath-led mobility and peaceful morning practice.

## Why This Concept Works

Open bamboo shalas catching dawn mist radiate calm grounded strength.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Yoga teacher (`@PERSON_REFERENCE`) wearing neutral oatmeal linen-cotton practice set
- `@PRODUCT_REFERENCE` (required): Natural cork-and-rubber yoga mat (`@PRODUCT_REFERENCE`) unrolled on polished teak shala floorboards
- `@LOCATION_REFERENCE` (required): Open-air tropical bamboo yoga shala (`@LOCATION_REFERENCE`) overlooking misty green palm valley at sunrise
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Yoga teacher (`@PERSON_REFERENCE`) wearing neutral oatmeal linen-cotton practice set)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Open-air tropical bamboo yoga shala (`@LOCATION_REFERENCE`) overlooking misty green palm valley at sunrise)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Natural cork-and-rubber yoga mat (`@PRODUCT_REFERENCE`) unrolled on polished teak shala floorboards)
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
0–5s: Smooth 35mm side glide as `@PERSON_REFERENCE` sweeps arms overhead in deep morning breath atop `@PRODUCT_REFERENCE`.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, practitioner flows gracefully through chaturanga into poised upward-facing dog.

## Main Production Prompt

### A. Video Objective
Sell mindful breath-led mobility and peaceful morning practice.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Yoga teacher (`@PERSON_REFERENCE`) wearing neutral oatmeal linen-cotton practice set. Natural cork-and-rubber yoga mat (`@PRODUCT_REFERENCE`) unrolled on polished teak shala floorboards.

### D. Environment, Physical Geography & Prop Continuity
Open-air tropical bamboo yoga shala (`@LOCATION_REFERENCE`) overlooking misty green palm valley at sunrise. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime gliding smoothly along teak floor parallel to mat, 24fps.

### F. Lighting
Warm 4100K golden sunrise pouring across teak floorboards and oatmeal fabric.

### G. Motion, Physics & Action Timing
0–5s: Smooth 35mm side glide as `@PERSON_REFERENCE` sweeps arms overhead in deep morning breath atop `@PRODUCT_REFERENCE`. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, practitioner flows gracefully through chaturanga into poised upward-facing dog.

### H. Audio
Gentle morning birdsong and soft calm yoga breath. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid unnatural twisted rubber limbs, extra toes, harsh spotlights, or distorted anatomy.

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

- Inspired by 2026 open-air bamboo yoga shala sunrise Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
