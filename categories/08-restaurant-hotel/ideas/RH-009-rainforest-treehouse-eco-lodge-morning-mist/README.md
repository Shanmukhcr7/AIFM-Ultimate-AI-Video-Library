# RH-009: The Rainforest Canopy Eco-Lodge Bamboo Balcony Mist

Category: Restaurant and Hotel Promotions
Subcategory: Eco-Lodges & Nature Retreats
Concept ID: RH-009
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Eco-travelers and nature retreat seekers aged 24–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

High in an emerald rainforest canopy (`@LOCATION_REFERENCE`), soft morning mist drifts calmly past a handwoven bamboo lodge deck (`@PRODUCT_REFERENCE`) holding a steaming coffee mug.

## Visual Hook

Soft white morning mist drifts through emerald rainforest treetops—wrapping an open bamboo eco-lodge deck in quiet serenity.

## Creative Objective

Sell unplugged rainforest immersion and peaceful morning stillness.

## Why This Concept Works

Slow drifting canopy mist evokes deep escapism and restorative calm.

## Required References

- `@PRODUCT_REFERENCE` (required): Handwoven bamboo canopy deck (`@PRODUCT_REFERENCE`) with hanging rattan chair and steaming ceramic coffee mug
- `@LOCATION_REFERENCE` (required): Lush emerald tropical rainforest canopy (`@LOCATION_REFERENCE`) veiled in slow drifting morning mist
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from \prompts/character-sheets/\ and \prompts/location/\n- Anchor Scene 2 with \@PREVIOUS_SCENE_LAST_FRAME\ to preserve continuity

## Production Assets Summary

- **Characters Required:** See \prompts/character-sheets/character-sheet.md\n- **Locations Required:** 1 primary location (\@LOCATION_REFERENCE\)
- **Props / Products Required:** \@PRODUCT_REFERENCE\n- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
0–5s: Smooth 35mm forward glide past steaming ceramic mug on `@PRODUCT_REFERENCE` toward open forest railing.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera clears the bamboo railing as mist drifts quietly between emerald canopy trees.

## Main Production Prompt

### A. Video Objective
Sell unplugged rainforest immersion and peaceful morning stillness.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Handwoven bamboo canopy deck (`@PRODUCT_REFERENCE`) with hanging rattan chair and steaming ceramic coffee mug.

### D. Environment, Physical Geography & Prop Continuity
Lush emerald tropical rainforest canopy (`@LOCATION_REFERENCE`) veiled in slow drifting morning mist. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime gliding slowly forward across bamboo deck, 24fps.

### F. Lighting
Soft diffused 5200K misty jungle morning light filtering through emerald leaves.

### G. Motion, Physics & Action Timing
0–5s: Smooth 35mm forward glide past steaming ceramic mug on `@PRODUCT_REFERENCE` toward open forest railing. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera clears the bamboo railing as mist drifts quietly between emerald canopy trees.

### H. Audio
Soft distant tropical birdsong and gentle rustling canopy leaves. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid harsh midday glare, artificial fog machine blast, plastic furniture, or flickering foliage.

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

- Inspired by 2026 rainforest eco-lodge canopy mist Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
