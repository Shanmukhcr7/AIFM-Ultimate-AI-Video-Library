# TT-027: The Deadvlei Fossilized Camel Thorn Trees & Amber Dune

Category: Travel and Tourism Cinematics
Subcategory: Desert & Canyon Frontiers
Concept ID: TT-027
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Expedition travelers and fine-art landscape lovers aged 25–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a cracked white Namib clay pan (`@LOCATION_REFERENCE`), blackened ancient camel thorn trees (`@PRODUCT_REFERENCE`) stand in stark graphic relief against a glowing burnt-orange sand dune.

## Visual Hook

Blackened 900-year-old skeletal trees stand frozen on white clay—silhouetted sharply against a towering burnt-orange Namib dune.

## Creative Objective

Showcase surreal natural color blocking found nowhere else on earth.

## Why This Concept Works

Black trees on white clay against orange dunes look like living surrealist painting.

## Required References

- `@PRODUCT_REFERENCE` (required): Blackened 900-year-old skeletal camel thorn trees (`@PRODUCT_REFERENCE`) standing starkly on cracked white clay pan
- `@LOCATION_REFERENCE` (required): Towering sunlit burnt-orange Namib sand dune (`@LOCATION_REFERENCE`) rising sharply behind white clay pan
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Towering sunlit burnt-orange Namib sand dune (`@LOCATION_REFERENCE`) rising sharply behind white clay pan)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Blackened 900-year-old skeletal camel thorn trees (`@PRODUCT_REFERENCE`) standing starkly on cracked white clay pan)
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
0–4s: Smooth 50mm glide across polygonal cracked white clay floor toward dark skeletal `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, burning orange dune wall glows brilliantly behind stark black branches.

## Main Production Prompt

### A. Video Objective
Showcase surreal natural color blocking found nowhere else on earth.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Blackened 900-year-old skeletal camel thorn trees (`@PRODUCT_REFERENCE`) standing starkly on cracked white clay pan.

### D. Environment, Physical Geography & Prop Continuity
Towering sunlit burnt-orange Namib sand dune (`@LOCATION_REFERENCE`) rising sharply behind white clay pan. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime gliding slowly across cracked white clay toward towering orange dune, 24fps.

### F. Lighting
Crisp 4400K low morning desert sun igniting towering orange dune while white pan stays cool.

### G. Motion, Physics & Action Timing
0–4s: Smooth 50mm glide across polygonal cracked white clay floor toward dark skeletal `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, burning orange dune wall glows brilliantly behind stark black branches.

### H. Audio
Hushed dry desert silence and faint crisp wind whisper. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid crowded tourist lines, parked safari 4x4s, garish oversaturated neon orange, or flickering branches.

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

- Inspired by 2026 Namibia Deadvlei morning contrast Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
