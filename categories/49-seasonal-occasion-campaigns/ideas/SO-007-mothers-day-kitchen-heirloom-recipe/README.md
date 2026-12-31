# SO-007: Mother's Day Handwritten Recipe

Category: Seasonal and Occasion-Based Campaigns
Subcategory: Mother's Day
Concept ID: SO-007
Duration: 30 seconds
Difficulty: Intermediate
Format: Multi-Scene Storytelling
Target Audience: Family gift buyers and home-cooking audiences
Recommended Platform: Instagram Reels / Facebook / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Pair a sentimental heirloom recipe card with a thoughtful Mother's Day kitchenware gift.

## Visual Hook

A flour-dusted handwritten recipe card from 1994 unlocks a quiet Sunday morning kitchen memory.

## Creative Objective

Sell personalized keepsakes, cookware, and Mother's Day gift bundles via heartfelt emotion.

## Why This Concept Works

Authentic intergenerational gestures outperform overt sales pitches on Mother's Day.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Adult daughter and mother smiling together in linen aprons kneading dough
- `@PRODUCT_REFERENCE` (required): Engraved wooden recipe keepsake box and heirloom ceramic mixing bowl
- `@LOCATION_REFERENCE` (required): Sun-drenched vintage family kitchen with brass utensils, herbs, and worn recipe cards
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Adult daughter and mother smiling together in linen aprons kneading dough)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sun-drenched vintage family kitchen with brass utensils, herbs, and worn recipe cards)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Engraved wooden recipe keepsake box and heirloom ceramic mixing bowl)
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
Close-up of weathered cursive ink on an old recipe card resting beside fresh flour.

Scene 2 (15–30s):
Duration: 15 seconds.
Mother and daughter laugh gently while opening the newly engraved wooden keepsake box.

## Main Production Prompt

### A. Video Objective
Sell personalized keepsakes, cookware, and Mother's Day gift bundles via heartfelt emotion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Adult daughter and mother smiling together in linen aprons kneading dough. Engraved wooden recipe keepsake box and heirloom ceramic mixing bowl.

### D. Environment, Physical Geography & Prop Continuity
Sun-drenched vintage family kitchen with brass utensils, herbs, and worn recipe cards. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Gentle handheld 35mm documentary follow moving between flour hands and warm smiles

### F. Lighting
Soft diffused morning kitchen window light with warm cream bounce

### G. Motion, Physics & Action Timing
Close-up of weathered cursive ink on an old recipe card resting beside fresh flour. Mother and daughter laugh gently while opening the newly engraved wooden keepsake box.

### H. Audio
Soft ceramic bowl clink, gentle laugh, quiet sifting of flour.

### I. Ending
Clean, balanced hero composition at 30s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
gibberish recipe handwriting, uncanny aging artifacts, extra hands, harsh flash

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

- Inspired by Mother's Day sentimental brand storytelling observed on YouTube and Facebook, 2026-05. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
