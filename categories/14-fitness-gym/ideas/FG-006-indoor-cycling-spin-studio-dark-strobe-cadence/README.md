# FG-006: The Boutique Spin Studio Synchronized Out-of-Saddle Climb

Category: Fitness and Gym Promotions
Subcategory: Boutique Group Classes
Concept ID: FG-006
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Cardio studio members and urban professionals aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a dark boutique cycling theater (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rises out of the saddle on a matte-black spin bike (`@PRODUCT_REFERENCE`) in rhythmic warm architectural light.

## Visual Hook

Out of the saddle in dark architectural amber light, a rhythmic climb drives heavy flywheel momentum across the studio.

## Creative Objective

Sell immersive music-and-light boutique cardio energy.

## Why This Concept Works

Moody architectural Amber lighting looks clean and premium compared to chaotic club lasers.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Lead cycling coach (`@PERSON_REFERENCE`) wearing sleek black athletic wear pedaling powerfully on podium bike
- `@PRODUCT_REFERENCE` (required): Matte-black belt-drive stationary studio spin bike (`@PRODUCT_REFERENCE`) with glowing flywheel rim
- `@LOCATION_REFERENCE` (required): Dark architectural boutique cycling theater (`@LOCATION_REFERENCE`) bathed in warm amber architectural wall wash
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Lead cycling coach (`@PERSON_REFERENCE`) wearing sleek black athletic wear pedaling powerfully on podium bike)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark architectural boutique cycling theater (`@LOCATION_REFERENCE`) bathed in warm amber architectural wall wash)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black belt-drive stationary studio spin bike (`@PRODUCT_REFERENCE`) with glowing flywheel rim)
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
0–4s: Tight 35mm close-up of spinning matte flywheel and steady pedal stroke on `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera rises smoothly framing `@PERSON_REFERENCE` driving crisp standing climb.

## Main Production Prompt

### A. Video Objective
Sell immersive music-and-light boutique cardio energy.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Lead cycling coach (`@PERSON_REFERENCE`) wearing sleek black athletic wear pedaling powerfully on podium bike. Matte-black belt-drive stationary studio spin bike (`@PRODUCT_REFERENCE`) with glowing flywheel rim.

### D. Environment, Physical Geography & Prop Continuity
Dark architectural boutique cycling theater (`@LOCATION_REFERENCE`) bathed in warm amber architectural wall wash. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime gliding smoothly low past spinning matte flywheel, 24fps.

### F. Lighting
Warm 3200K architectural amber side-rim sculpting silhouette against deep studio dark.

### G. Motion, Physics & Action Timing
0–4s: Tight 35mm close-up of spinning matte flywheel and steady pedal stroke on `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera rises smoothly framing `@PERSON_REFERENCE` driving crisp standing climb.

### H. Audio
Smooth rhythmic belt-drive flywheel whirr and steady athletic breathing. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid blinding chaotic rainbow disco strobe, wobbling bent bike frame, extra legs, or distorted hands.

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

- Inspired by 2026 boutique cycling theater architectural light Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
