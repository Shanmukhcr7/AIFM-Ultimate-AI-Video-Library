# SS-058: Open-Source Startup Global Contributor Desk Chain

Category: Startup and SaaS Commercials
Subcategory: Open-Source Startups
Concept ID: SS-058
Duration: 15 seconds
Difficulty: Beginner
Format: Multi-Scene Image-to-Video
Target Audience: Developers, open-source maintainers, devtool VCs
Recommended Platform: X/Twitter, GitHub, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate global open-source community momentum for an open-core startup.

## Visual Hook

One developer pushing a clean fix at night, matching seamlessly to another maintainer merging it in morning sun.

## Creative Objective

Build contributor goodwill and enterprise trust around active open-source velocity.

## Why This Concept Works

Humanizing distant contributors builds massive organic warmth in dev communities.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Two independent developers in distinct time zones (sunny Berlin balcony & warm evening Bangalore study) smiling as commits land.
- `@PRODUCT_REFERENCE` (required): Clean laptops displaying crisp green merge/build checkmarks.
- `@LOCATION_REFERENCE` (required): Warm evening home study matching cleanly to bright sunlit European balcony desk.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Two independent developers in distinct time zones (sunny Berlin balcony & warm evening Bangalore study) smiling as commits land.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening home study matching cleanly to bright sunlit European balcony desk.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean laptops displaying crisp green merge/build checkmarks.)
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
Developer in warm evening study types final test, smiles, and presses Enter to push cleanly.

Scene 2 (7–15s):
Duration: 8 seconds.
Match cut to sunlit morning maintainer tapping 'Merge' calmly with coffee beside.

## Main Production Prompt

### A. Video Objective
Build contributor goodwill and enterprise trust around active open-source velocity.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Two independent developers in distinct time zones (sunny Berlin balcony & warm evening Bangalore study) smiling as commits land.. Clean laptops displaying crisp green merge/build checkmarks..

### D. Environment, Physical Geography & Prop Continuity
Warm evening home study matching cleanly to bright sunlit European balcony desk.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Matched 50mm side push-in on laptops across warm evening study and bright morning balcony.

### F. Lighting
Warm desk lamp in Scene 1; crisp morning balcony sun in Scene 2.

### G. Motion, Physics & Action Timing
Developer in warm evening study types final test, smiles, and presses Enter to push cleanly. Match cut to sunlit morning maintainer tapping 'Merge' calmly with coffee beside.

### H. Audio
Crisp mechanical key press transitioning cleanly into morning espresso clink and soft chime.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
garbled unreadable code screens, extra fingers, stiff fake smiles, watermark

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

- Inspired by Inspired by open-source devtool launch weeks on X/Twitter (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
