# CB-034: B2B Acoustic Phone Pod Office Silence Transition

Category: Corporate and Business Promotions
Subcategory: Office Infrastructure
Concept ID: CB-034
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Workplace designers, facilities directors
Recommended Platform: LinkedIn, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Demonstrate acoustic isolation visually and sonically in one seamless 10-second move.

## Visual Hook

Glass door latching shut to instantly isolate calm focused stillness inside a busy open office.

## Creative Objective

Sell modular office acoustic booths to facilities and HR buyers.

## Why This Concept Works

Audio-visual contrast between open-office bustle and instant calm sells the core benefit immediately.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 32-year-old product lead in a crisp olive overshirt stepping into a glass-fronted felt office pod.
- `@PRODUCT_REFERENCE` (required): Minimalist oak-and-charcoal soundproof acoustic office pod with tempered glass door.
- `@LOCATION_REFERENCE` (required): Bustling open-plan corporate office floor with colleagues conversing in background.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 32-year-old product lead in a crisp olive overshirt stepping into a glass-fronted felt office pod.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bustling open-plan corporate office floor with colleagues conversing in background.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist oak-and-charcoal soundproof acoustic office pod with tempered glass door.)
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
Product lead walks past busy desks and steps smoothly inside the warm oak-framed acoustic pod.

Scene 2 (5–10s):
Duration: 5 seconds.
Glass door closes with a soft seal; camera pushes gently through glass as speaker begins a calm call.

## Main Production Prompt

### A. Video Objective
Sell modular office acoustic booths to facilities and HR buyers.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 32-year-old product lead in a crisp olive overshirt stepping into a glass-fronted felt office pod.. Minimalist oak-and-charcoal soundproof acoustic office pod with tempered glass door..

### D. Environment, Physical Geography & Prop Continuity
Bustling open-plan corporate office floor with colleagues conversing in background.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth dolly push following the speaker through the glass door as it closes softly.

### F. Lighting
Cool bright open-office daylight outside; warm focused 3500K task light inside the felt pod.

### G. Motion, Physics & Action Timing
Product lead walks past busy desks and steps smoothly inside the warm oak-framed acoustic pod. Glass door closes with a soft seal; camera pushes gently through glass as speaker begins a calm call.

### H. Audio
Open office chatter cutting sharply to peaceful muffled silence the instant the glass door latches.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
distorted glass reflections, warped door frame, extra fingers, flickering ceiling lights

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

- Inspired by Inspired by workplace furniture brand demos on LinkedIn (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
