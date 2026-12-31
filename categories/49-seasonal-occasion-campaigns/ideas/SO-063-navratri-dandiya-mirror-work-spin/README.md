# SO-063: Navratri Mirror-Work Skirt Spin

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Festival Seasonal Campaigns
Concept ID: SO-063
Duration: 15 seconds
Difficulty: Intermediate
Format: Personalised (@PERSON_REFERENCE + @OUTFIT_REFERENCE)
Target Audience: Festive ethnic fashion and jewelry buyers
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Showcase festive ethnic apparel movement and mirror-work sparkle in motion.

## Visual Hook

Hundreds of tiny sewn mirrors scatter warm festival light across stone in one crisp spin.

## Creative Objective

Promote Navratri festive collections, oxidized jewelry, and dance events.

## Why This Concept Works

Slow-motion skirt twirls catch light across embroidery far better than static photos.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Creator in embroidered indigo and crimson chaniya choli spinning joyfully
- `@PRODUCT_REFERENCE` (required): Hand-embroidered Kutchi mirror-work lehenga skirt and oxidized silver bangles
- `@LOCATION_REFERENCE` (required): Festive stone courtyard strung with warm marigold and bulb garlands at night
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator in embroidered indigo and crimson chaniya choli spinning joyfully)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Festive stone courtyard strung with warm marigold and bulb garlands at night)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-embroidered Kutchi mirror-work lehenga skirt and oxidized silver bangles)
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
Creator steps forward tapping lacquered dandiya sticks once in golden light.

Scene 2 (7–15s):
Duration: 8 seconds.
They spin gracefully as the full flared embroidered skirt blooms wide in slow motion.

## Main Production Prompt

### A. Video Objective
Promote Navratri festive collections, oxidized jewelry, and dance events.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Creator in embroidered indigo and crimson chaniya choli spinning joyfully. Hand-embroidered Kutchi mirror-work lehenga skirt and oxidized silver bangles.

### D. Environment, Physical Geography & Prop Continuity
Festive stone courtyard strung with warm marigold and bulb garlands at night. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 35mm wide-angle arc tracking smoothly around full circular skirt flare

### F. Lighting
Warm festival string bulbs catching silver mirrors against deep indigo evening sky

### G. Motion, Physics & Action Timing
Creator steps forward tapping lacquered dandiya sticks once in golden light. They spin gracefully as the full flared embroidered skirt blooms wide in slow motion.

### H. Audio
Crisp wooden dandiya click, rhythmic silver anklet ghungroo chime, upbeat drum pulse.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
morphing skirt patterns, extra arms, blurry distorted face during spin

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

- Inspired by Navratri outfit spin Reels observed on Instagram India, 2025-10. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
