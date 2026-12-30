# AA-054: Deep Powder Snowboarder Pillowy Cliff Drop

Category: Action and Adventure
Subcategory: Winter Action Sports
Concept ID: AA-054
Duration: 10 seconds
Difficulty: Intermediate
Format: Text-to-Video + Image-to-Video
Target Audience: Snowboarders, winter action fans
Recommended Platform: Instagram Reels, YouTube Shorts, TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture dreamy effortless backcountry pillow-line flow.

## Visual Hook

Floating weightlessly from one snowy pine pillow to the next before disappearing waist-deep in powder.

## Creative Objective

Teach soft pillow-landing snow puff and silky backcountry flow.

## Why This Concept Works

Pillow-line snowboarding looks like surfing clouds through pines.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A smooth freeride snowboarder in sage snow jacket dropping effortlessly off snowy pine pillow ledges.
- `@PRODUCT_REFERENCE` (required): Wide powder snowboard sinking deeply into soft untouched champagne snow.
- `@LOCATION_REFERENCE` (required): Sunlit old-growth snowy pine forest pillow-line chute.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A smooth freeride snowboarder in sage snow jacket dropping effortlessly off snowy pine pillow ledges.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit old-growth snowy pine forest pillow-line chute.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wide powder snowboard sinking deeply into soft untouched champagne snow.)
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
Snowboarder pops cleanly off snowy tree-stump pillow floating softly through bright pine air.

Scene 2 (5–10s):
Duration: 5 seconds.
Board touches down silently into billowing waist-deep white powder cloud spraying sparkles.

## Main Production Prompt

### A. Video Objective
Teach soft pillow-landing snow puff and silky backcountry flow.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A smooth freeride snowboarder in sage snow jacket dropping effortlessly off snowy pine pillow ledges.. Wide powder snowboard sinking deeply into soft untouched champagne snow..

### D. Environment, Physical Geography & Prop Continuity
Sunlit old-growth snowy pine forest pillow-line chute.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 24mm aerial drone chase weaving cleanly between snowy pines right behind rider.

### F. Lighting
Warm afternoon winter sunbeams slanting across sparkling deep snow pillows.

### G. Motion, Physics & Action Timing
Snowboarder pops cleanly off snowy tree-stump pillow floating softly through bright pine air. Board touches down silently into billowing waist-deep white powder cloud spraying sparkles.

### H. Audio
Soft rhythmic *POOF* snow landing, peaceful forest wind, quiet joyful ride-out.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
tree-well crash burial, distorted snowboard, extra limbs, watermark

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

- Inspired by Inspired by Travis Rice / Natural Selection pillow-line clips (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
