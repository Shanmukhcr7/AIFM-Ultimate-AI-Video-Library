# SS-051: AI Executive Inbox SaaS Morning Priority Breeze

Category: Startup and SaaS Commercials
Subcategory: Email & Comms SaaS
Concept ID: SS-051
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: CEOs, investors, busy executives
Recommended Platform: X/Twitter, LinkedIn, Product Hunt
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Sell high-speed keyboard-first AI email triage around morning serenity.

## Visual Hook

Clearing 80 morning emails down to three calm amber priorities before finishing your first espresso.

## Creative Objective

Convert busy founders and VCs to AI-assisted inbox SaaS.

## Why This Concept Works

Clean morning light + effortless keyboard flow embodies high-agency productivity.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A calm 37-year-old executive tapping Spacebar lightly on a silver laptop at a sunny breakfast counter.
- `@PRODUCT_REFERENCE` (required): Clean laptop screen showing only three prioritized amber-starred threads.
- `@LOCATION_REFERENCE` (required): Bright sunlit modern kitchen breakfast bar with fresh orange juice and porcelain espresso.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A calm 37-year-old executive tapping Spacebar lightly on a silver laptop at a sunny breakfast counter.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit modern kitchen breakfast bar with fresh orange juice and porcelain espresso.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean laptop screen showing only three prioritized amber-starred threads.)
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
Executive taps two crisp shortcuts calmly on silver laptop keyboard.

Scene 2 (5–10s):
Duration: 5 seconds.
Screen settles onto three clean prioritized threads as executive smiles calmly and lifts espresso.

## Main Production Prompt

### A. Video Objective
Convert busy founders and VCs to AI-assisted inbox SaaS.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A calm 37-year-old executive tapping Spacebar lightly on a silver laptop at a sunny breakfast counter.. Clean laptop screen showing only three prioritized amber-starred threads..

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit modern kitchen breakfast bar with fresh orange juice and porcelain espresso.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm arc from sunlit breakfast espresso to calm executive keyboard tap.

### F. Lighting
Warm crisp 8 AM sunlight streaming across white marble counter.

### G. Motion, Physics & Action Timing
Executive taps two crisp shortcuts calmly on silver laptop keyboard. Screen settles onto three clean prioritized threads as executive smiles calmly and lifts espresso.

### H. Audio
Two crisp light key taps, pleasant soft swoosh, gentle porcelain lift.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
garbled unreadable email walls, extra fingers, flickering screen, watermark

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

- Inspired by Inspired by Superhuman/Shortwave-style inbox SaaS ads on X/Twitter (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
