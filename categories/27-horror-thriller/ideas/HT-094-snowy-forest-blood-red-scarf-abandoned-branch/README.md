# HT-094: Silent Snowy Woods Snagged Red Scarf Mystery

Category: Horror and Thriller
Subcategory: Nordic Noir Mystery
Concept ID: HT-094
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: True-crime, Nordic-noir & thriller fans
Recommended Platform: YouTube, Vimeo, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Establish chilling Nordic-Noir investigative mystery purely with crimson-on-white color contrast.

## Visual Hook

One vibrant crimson wool scarf fluttering silently on a frosted pine branch in endless white Nordic snow.

## Creative Objective

Teach stark crimson wool color pop against pure white snow and pine bark.

## Why This Concept Works

Nordic-Noir clues in pristine white snow feel deeply haunting and literary.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A somber search detective's gloved hand gently lifting a bright crimson wool scarf snagged on frosted pine branch.
- `@PRODUCT_REFERENCE` (required): Vibrant crimson knit wool scarf fluttering starkly against pure white winter snow.
- `@LOCATION_REFERENCE` (required): Hushed snow-blanketed Scandinavian pine forest at pale dawn.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A somber search detective's gloved hand gently lifting a bright crimson wool scarf snagged on frosted pine branch.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Hushed snow-blanketed Scandinavian pine forest at pale dawn.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Vibrant crimson knit wool scarf fluttering starkly against pure white winter snow.)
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
Bright red knitted scarf flutters quietly snagged on low frosted pine twig in endless white woods.

Scene 2 (5–10s):
Duration: 5 seconds.
Detective's dark gloved hand reaches gently in holding scarf still while looking gravely down snowy trail.

## Main Production Prompt

### A. Video Objective
Teach stark crimson wool color pop against pure white snow and pine bark.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A somber search detective's gloved hand gently lifting a bright crimson wool scarf snagged on frosted pine branch.. Vibrant crimson knit wool scarf fluttering starkly against pure white winter snow..

### D. Environment, Physical Geography & Prop Continuity
Hushed snow-blanketed Scandinavian pine forest at pale dawn.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 65mm push-in through frosted branches onto fluttering crimson scarf as gloved hand enters.

### F. Lighting
Soft cold pale Nordic winter dawn making crimson wool pop starkly.

### G. Motion, Physics & Action Timing
Bright red knitted scarf flutters quietly snagged on low frosted pine twig in endless white woods. Detective's dark gloved hand reaches gently in holding scarf still while looking gravely down snowy trail.

### H. Audio
Cold silent winter forest wind, crisp snow crunch, mournful sparse solo cello note.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
bloody gore mess, distorted hands, extra fingers, watermark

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

- Inspired by Inspired by Girl with the Dragon Tattoo / Nordic Noir cinematography (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
