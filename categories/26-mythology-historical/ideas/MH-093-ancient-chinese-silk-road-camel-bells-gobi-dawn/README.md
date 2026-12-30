# MH-093: Gobi Desert Dawn Bactrian Camel Silk Caravan

Category: Mythology and Historical Cinematics
Subcategory: Silk Road Expedition
Concept ID: MH-093
Duration: 15 seconds
Difficulty: Beginner
Format: Text-to-Video
Target Audience: Asian history, travel & cinema fans
Recommended Platform: YouTube, Instagram Reels, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capture the harsh beauty of Central Asian Silk Road winter crossings.

## Visual Hook

Breath steaming in freezing Gobi dawn as woolly two-humped Silk Road camels file toward distant snow peaks.

## Creative Objective

Teach frosty morning steam breath and distant snow-capped mountain backdrop.

## Why This Concept Works

Two-humped Bactrian camels in frosty desert sunrise look fiercely authentic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Silk-robed Tang caravan guides walking calmly alongside heavily laden two-humped Bactrian camels.
- `@PRODUCT_REFERENCE` (required): Shaggy winter-coated Bactrian camels laden with colorful tied silk bolts and brass bells.
- `@LOCATION_REFERENCE` (required): Vast windswept Gobi desert gravel-and-dune basin at frosty golden sunrise.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Silk-robed Tang caravan guides walking calmly alongside heavily laden two-humped Bactrian camels.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Vast windswept Gobi desert gravel-and-dune basin at frosty golden sunrise.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Shaggy winter-coated Bactrian camels laden with colorful tied silk bolts and brass bells.)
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
Shaggy Bactrian camels file steadily across frost-dusted Gobi gravel casting long golden shadows.

Scene 2 (7–15s):
Duration: 8 seconds.
Camera pans gently revealing snow-crowned Tian Shan peaks glowing pink on distant horizon.

## Main Production Prompt

### A. Video Objective
Teach frosty morning steam breath and distant snow-capped mountain backdrop.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Silk-robed Tang caravan guides walking calmly alongside heavily laden two-humped Bactrian camels.. Shaggy winter-coated Bactrian camels laden with colorful tied silk bolts and brass bells..

### D. Environment, Physical Geography & Prop Continuity
Vast windswept Gobi desert gravel-and-dune basin at frosty golden sunrise.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 35mm lateral dolly tracking steadily beside shaggy camel hooves and colorful silk packs.

### F. Lighting
Low crisp golden desert sunrise lighting frosty camel coats and steaming breath.

### G. Motion, Physics & Action Timing
Shaggy Bactrian camels file steadily across frost-dusted Gobi gravel casting long golden shadows. Camera pans gently revealing snow-crowned Tian Shan peaks glowing pink on distant horizon.

### H. Audio
Rhythmic resonant bronze camel neck bells, dry gravel crunch, cold desert wind.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern desert highway poles, distorted extra camel humps, extra legs, watermark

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

- Inspired by Inspired by Silk Road Bactrian caravan documentaries (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
