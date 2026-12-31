# SO-006: Winter Cashmere Fireside Wrap

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Winter Campaigns
Concept ID: SO-006
Duration: 20 seconds
Difficulty: Intermediate
Format: Personalised (@PERSON_REFERENCE + @OUTFIT_REFERENCE)
Target Audience: Apparel shoppers and winter gift buyers
Recommended Platform: Instagram Reels / YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Contrast crisp blue snowfall outside with enveloping tactile warmth beside a stone fireplace.

## Visual Hook

Frost crystals melt on window glass as ultra-soft camel cashmere drapes warmly across shoulders.

## Creative Objective

Drive winter knitwear sales with visceral softness and warmth cues.

## Why This Concept Works

Visual temperature contrast makes winter apparel immediately desirable.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator in ivory ribbed cashmere turtleneck wrapping an oversized camel scarf
- `@PRODUCT_REFERENCE` (required): 100% brushed Mongolian cashmere scarf and knit winter capsule
- `@LOCATION_REFERENCE` (required): Nordic timber cabin lounge with crackling stone hearth and snow falling outside tall panes
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator in ivory ribbed cashmere turtleneck wrapping an oversized camel scarf)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Nordic timber cabin lounge with crackling stone hearth and snow falling outside tall panes)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (100% brushed Mongolian cashmere scarf and knit winter capsule)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Snowflakes drift silently past dark pine trees while the creator steps near the hearth.

Scene 2 (10–20s):
Duration: 10 seconds.
They wrap the thick brushed scarf around their collar, highlighting rich woven fibers.

## Main Production Prompt

### A. Video Objective
Drive winter knitwear sales with visceral softness and warmth cues.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator in ivory ribbed cashmere turtleneck wrapping an oversized camel scarf. 100% brushed Mongolian cashmere scarf and knit winter capsule.

### D. Environment, Physical Geography & Prop Continuity
Nordic timber cabin lounge with crackling stone hearth and snow falling outside tall panes. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 50mm arc orbit from icy windowpane into warm fireside close-up

### F. Lighting
Warm dancing hearth glow key light against cool icy blue window fill

### G. Motion, Physics & Action Timing
Snowflakes drift silently past dark pine trees while the creator steps near the hearth. They wrap the thick brushed scarf around their collar, highlighting rich woven fibers.

### H. Audio
Crackling dry cedar logs, soft wool brush, muffled winter wind outside.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
plastic knit texture, stiff scarf physics, morphing facial likeness, blown-out fire highlights

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Winter luxury knitwear temperature-contrast ads observed on Vimeo, 2026-11. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
