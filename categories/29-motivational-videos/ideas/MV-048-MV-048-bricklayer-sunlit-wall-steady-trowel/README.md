# MV-048: Bricklayer Sunlit Wall Steady Trowel

Category: Motivational Videos
Subcategory: Daily Hustle
Concept ID: MV-048
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Tradespeople, build-brick-by-brick mindset channels
Recommended Platform: YouTube Shorts / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Visualizing the classic brick-by-brick philosophy through skilled crisp masonry rhythm.

## Visual Hook

You don't build a wall overnight—you lay one clean level brick at a time.

## Creative Objective

Teach clean mortar trowel spread and satisfying firm brick tap alignment.

## Why This Concept Works

Brick-by-brick discipline is one of the most quoted success truths worldwide.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Skilled mason in dusty work gloves (@PERSON_REFERENCE) laying one crisp brick level with practiced ease.
- `@PRODUCT_REFERENCE` (required): Steel pointing trowel spreading clean mortar ribbon beneath red clay brick.
- `@LOCATION_REFERENCE` (required): Sunlit open construction scaffold overlooking rising warm city skyline.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Skilled mason in dusty work gloves (@PERSON_REFERENCE) laying one crisp brick level with practiced ease.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit open construction scaffold overlooking rising warm city skyline.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Steel pointing trowel spreading clean mortar ribbon beneath red clay brick.)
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
Steel trowel scoops clean mortar ribbon smoothly along top course of red bricks.

Scene 2 (7–15s):
Duration: 8 seconds.
Gloved hand sets fresh clay brick firmly onto mortar, taps gently level with handle, and trims edge.

## Main Production Prompt

### A. Video Objective
Teach clean mortar trowel spread and satisfying firm brick tap alignment.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Skilled mason in dusty work gloves (@PERSON_REFERENCE) laying one crisp brick level with practiced ease.. Steel pointing trowel spreading clean mortar ribbon beneath red clay brick..

### D. Environment, Physical Geography & Prop Continuity
Sunlit open construction scaffold overlooking rising warm city skyline.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm close-to-medium glide beside mason's string line watching brick settle level.

### F. Lighting
Crisp golden morning sun warming red clay texture and silver steel trowel.

### G. Motion, Physics & Action Timing
Steel trowel scoops clean mortar ribbon smoothly along top course of red bricks. Gloved hand sets fresh clay brick firmly onto mortar, taps gently level with handle, and trims edge.

### H. Audio
Crisp gritty mortar spread, solid dull wood-handle tap on brick, morning breeze.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
crooked wobbling wall, mortar morphing into water, extra fingers in glove, watermark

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

- Inspired by Inspired by brick-by-brick craft mindset shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
