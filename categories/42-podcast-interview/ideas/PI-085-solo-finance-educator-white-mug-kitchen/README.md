# PI-085: Sunday-Morning Personal Finance Chat At Kitchen Island

Category: Podcast and Interview Videos
Subcategory: Remote & Solo Commentary
Concept ID: PI-085
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Personal finance creators, approachable wealth coaches, AIFM students
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Approachable anti-hype personal finance commentary clip.

## Visual Hook

Forget Wall Street suits—here's one calm Sunday-morning money habit that changes your year.

## Creative Objective

Deliver warm trustworthy friend-at-the-kitchen-island tone.

## Why This Concept Works

Warm kitchen-island finance advice feels far more relatable than Lambo hype.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE educator in soft sage sweater leaning comfortably on sunlit marble island.
- `@PRODUCT_REFERENCE` (required): Clean ceramic mug, open tablet, and discreet wireless collar mic.
- `@LOCATION_REFERENCE` (required): Bright welcoming modern kitchen island bathed in morning sun.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE educator in soft sage sweater leaning comfortably on sunlit marble island.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright welcoming modern kitchen island bathed in morning sun.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean ceramic mug, open tablet, and discreet wireless collar mic.)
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
@PERSON_REFERENCE leans comfortably against bright marble island holding warm mug.

Scene 2 (7–15s):
Duration: 8 seconds.
Counts three clear simple budget steps on fingers with reassuring warm smile.

## Main Production Prompt

### A. Video Objective
Deliver warm trustworthy friend-at-the-kitchen-island tone.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE educator in soft sage sweater leaning comfortably on sunlit marble island.. Clean ceramic mug, open tablet, and discreet wireless collar mic..

### D. Environment, Physical Geography & Prop Continuity
Bright welcoming modern kitchen island bathed in morning sun.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm steady friendly medium shot with soft sunlit kitchen depth behind.

### F. Lighting
Bright warm morning kitchen window daylight.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE leans comfortably against bright marble island holding warm mug. Counts three clear simple budget steps on fingers with reassuring warm smile.

### H. Audio
@VOICE_REFERENCE calm reassuring financial tip in crisp clean audio.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
flashy fake cash stacks, stressed yelling face, extra fingers, watermark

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

- Inspired by Inspired by calm approachable personal-finance TikToks (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
