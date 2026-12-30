# FG-023: The Alpine Ridgeline Trail Runner Above Dawn Cloud Sea

Category: Fitness and Gym Promotions
Subcategory: Running & Endurance
Concept ID: FG-023
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Trail runners and outdoor endurance athletes aged 20–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a sunlit alpine singletrack ridge (`@PRODUCT_REFERENCE`) above a rolling cloud sea (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` runs steadily through golden sunrise light.

## Visual Hook

Light trail strides kick up golden morning dust along a knife-edge alpine ridge above endless white clouds.

## Creative Objective

Sell trail-running endurance and outdoor athletic freedom.

## Why This Concept Works

Ridgeline runners framed against dawn cloud seas embody ultimate freedom.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Trail runner (`@PERSON_REFERENCE`) wearing lightweight hydration vest and dark trail shorts
- `@PRODUCT_REFERENCE` (required): Narrow rocky mountain singletrack ridge trail (`@PRODUCT_REFERENCE`) winding along golden dawn alpine crest
- `@LOCATION_REFERENCE` (required): High alpine mountain ridge (`@LOCATION_REFERENCE`) suspended above rolling white valley cloud sea at sunrise
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Trail runner (`@PERSON_REFERENCE`) wearing lightweight hydration vest and dark trail shorts)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — High alpine mountain ridge (`@LOCATION_REFERENCE`) suspended above rolling white valley cloud sea at sunrise)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Narrow rocky mountain singletrack ridge trail (`@PRODUCT_REFERENCE`) winding along golden dawn alpine crest)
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
0–5s: Smooth 28mm tracking shot of agile trail shoes gripping rocky `@PRODUCT_REFERENCE`.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera pulls slightly wide showing `@PERSON_REFERENCE` running cleanly above white cloud sea.

## Main Production Prompt

### A. Video Objective
Sell trail-running endurance and outdoor athletic freedom.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Trail runner (`@PERSON_REFERENCE`) wearing lightweight hydration vest and dark trail shorts. Narrow rocky mountain singletrack ridge trail (`@PRODUCT_REFERENCE`) winding along golden dawn alpine crest.

### D. Environment, Physical Geography & Prop Continuity
High alpine mountain ridge (`@LOCATION_REFERENCE`) suspended above rolling white valley cloud sea at sunrise. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
28mm wide smooth side-tracking glide along mountain crest, 24fps.

### F. Lighting
Warm 3900K golden sunrise side-lighting catching trail dust and mountain horizon.

### G. Motion, Physics & Action Timing
0–5s: Smooth 28mm tracking shot of agile trail shoes gripping rocky `@PRODUCT_REFERENCE`. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera pulls slightly wide showing `@PERSON_REFERENCE` running cleanly above white cloud sea.

### H. Audio
Crisp rhythmic trail-gravel footsteps and brisk mountain ridge breeze. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid slipping falling tumbles, crowded tourist trails, plastic litter, or distorted legs.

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

- Inspired by 2026 alpine ridge trail runner dawn cloud sea Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
