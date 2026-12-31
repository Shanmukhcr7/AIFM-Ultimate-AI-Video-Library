# WE-082: Master Safa Artist Pleating Royal Silk Wedding Turban

Category: Wedding and Event Promotions
Subcategory: Wedding Fashion, Jewelry & Styling
Concept ID: WE-082
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Indian groom stylists, bespoke safa houses, AIFM students
Recommended Platform: Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Groom styling craft ritual celebrating traditional safa tying.

## Visual Hook

Ten yards of sheer pastel silk fold cleanly into regal royal pleats crowned by a pearl kalgi.

## Creative Objective

Keep crisp parallel fabric folds and jewel brooch placement clean.

## Why This Concept Works

Groom safa-tying transitions perform strongly in modern Indian wedding reels.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE groom sitting calmly as master artist wraps crisp pastel-rose silk safa pleats.
- `@PRODUCT_REFERENCE` (required): Hand-pleated pastel rose Chanderi silk safa crowned with emerald-and-pearl kalgi brooch.
- `@LOCATION_REFERENCE` (required): Sunlit heritage suite mirror corner.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE groom sitting calmly as master artist wraps crisp pastel-rose silk safa pleats.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit heritage suite mirror corner.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-pleated pastel rose Chanderi silk safa crowned with emerald-and-pearl kalgi brooch.)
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
Skilled hands sweep long pastel-rose silk cleanly around groom's brow in crisp parallel layers.

Scene 2 (7–15s):
Duration: 8 seconds.
Emerald-and-pearl kalgi brooch pins securely; @PERSON_REFERENCE adjusts collar with confident smile.

## Main Production Prompt

### A. Video Objective
Keep crisp parallel fabric folds and jewel brooch placement clean.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE groom sitting calmly as master artist wraps crisp pastel-rose silk safa pleats.. Hand-pleated pastel rose Chanderi silk safa crowned with emerald-and-pearl kalgi brooch..

### D. Environment, Physical Geography & Prop Continuity
Sunlit heritage suite mirror corner.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm smooth over-mirror glide watching final crisp silk fold tuck and kalgi pin cleanly.

### F. Lighting
Warm morning suite window light highlighting delicate gold tissue sheen.

### G. Motion, Physics & Action Timing
Skilled hands sweep long pastel-rose silk cleanly around groom's brow in crisp parallel layers. Emerald-and-pearl kalgi brooch pins securely; @PERSON_REFERENCE adjusts collar with confident smile.

### H. Audio
Crisp sheer silk rustle, subtle brooch pin click, warm upbeat shehnai groove.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
messy drooping turban, crooked brooch, extra fingers, watermark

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

- Inspired by Inspired by Jaipur royal groom safa-tying reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
