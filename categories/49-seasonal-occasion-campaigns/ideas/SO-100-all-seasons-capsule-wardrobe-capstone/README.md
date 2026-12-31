# SO-100: Four-Season Capsule Wardrobe Loop

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Year-Round Capstone
Concept ID: SO-100
Duration: 30 seconds
Difficulty: Advanced
Format: Personalised (@PERSON_REFERENCE + @OUTFIT_REFERENCE + @LOCATION_REFERENCE)
Target Audience: Fashion brands, creators, and AIFM students
Recommended Platform: Instagram Reels / YouTube Shorts / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Capstone multi-season continuity reel demonstrating how @PERSON_REFERENCE and @PREVIOUS_SCENE_LAST_FRAME unify year-round campaigns.

## Visual Hook

One uninterrupted walking stride carries the same creator seamlessly from spring blossoms to winter snow.

## Creative Objective

Showcase timeless year-round capsule brands and teach AIFM creators seasonal match-cut transitions.

## Why This Concept Works

Seamless four-season walk loops are among the highest-saved creative benchmarks on social media.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator in timeless camel wool coat and crisp white shirt walking seamlessly through four seasons
- `@PRODUCT_REFERENCE` (required): Modular four-season capsule wardrobe anchored by tailored camel coat and leather tote
- `@LOCATION_REFERENCE` (required): One continuous tree-lined avenue shifting cleanly from spring blossoms to summer sun, autumn leaves, and winter snow
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator in timeless camel wool coat and crisp white shirt walking seamlessly through four seasons)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — One continuous tree-lined avenue shifting cleanly from spring blossoms to summer sun, autumn leaves, and winter snow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Modular four-season capsule wardrobe anchored by tailored camel coat and leather tote)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–15s, Scene 2: 15–30s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–15s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (15–30s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–15s):
Duration: 15 seconds.
Creator strides smoothly past blooming spring cherry trees into warm golden summer shade.

Scene 2 (15–30s):
Duration: 15 seconds.
Using @PREVIOUS_SCENE_LAST_FRAME, stride continues seamlessly through swirling amber autumn leaves into crisp winter snowfall.

## Main Production Prompt

### A. Video Objective
Showcase timeless year-round capsule brands and teach AIFM creators seasonal match-cut transitions.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator in timeless camel wool coat and crisp white shirt walking seamlessly through four seasons. Modular four-season capsule wardrobe anchored by tailored camel coat and leather tote.

### D. Environment, Physical Geography & Prop Continuity
One continuous tree-lined avenue shifting cleanly from spring blossoms to summer sun, autumn leaves, and winter snow. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Continuous 35mm lateral tracking dolly matching exact stride cadence across seasonal cuts

### F. Lighting
Consistent soft directional side-light shifting hue from pastel spring, bright summer, amber autumn, to cool winter

### G. Motion, Physics & Action Timing
Creator strides smoothly past blooming spring cherry trees into warm golden summer shade. Using @PREVIOUS_SCENE_LAST_FRAME, stride continues seamlessly through swirling amber autumn leaves into crisp winter snowfall.

### H. Audio
Continuous rhythmic footsteps adapting subtly from spring petals to autumn leaves and winter snow.

### I. Ending
Clean, balanced hero composition at 30s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
breaking stride continuity, morphing facial identity, flickering coat color, teleporting background buildings

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 15s / 15s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Seamless four-season walking match-cut benchmark observed across Vimeo and Instagram, 2026-08. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
