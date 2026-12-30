# CB-005: Fintech Payment Terminal Retail Counter Speed Test

Category: Corporate and Business Promotions
Subcategory: Fintech & Payments
Concept ID: CB-005
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Retail merchants, hospitality owners, SMEs
Recommended Platform: Instagram Reels, LinkedIn, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Prove transaction speed in a real-world rush setting with zero friction and tactile hardware polish.

## Visual Hook

Instantaneous tap-to-emerald-checkmark in real time while espresso crema settles beside it.

## Creative Objective

Drive B2B merchant sign-ups by highlighting sub-second checkout reliability.

## Why This Concept Works

Relatable everyday retail friction solved cleanly in 10 seconds outperforms feature lists.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Close-up of a barista's hand and a customer's hand holding a matte-black NFC card.
- `@PRODUCT_REFERENCE` (required): Sleek white-and-slate compact countertop smart payment terminal with crisp high-contrast OLED screen.
- `@LOCATION_REFERENCE` (required): Warm modern specialty coffee shop marble counter with ceramic espresso cup and soft morning bustle behind.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Close-up of a barista's hand and a customer's hand holding a matte-black NFC card.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm modern specialty coffee shop marble counter with ceramic espresso cup and soft morning bustle behind.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek white-and-slate compact countertop smart payment terminal with crisp high-contrast OLED screen.)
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
Customer taps matte-black card smoothly onto the compact terminal reader beside a steaming espresso cup.

Scene 2 (5–10s):
Duration: 5 seconds.
Screen flashes crisp emerald approval checkmark instantly as barista slides the cup forward with a subtle nod.

## Main Production Prompt

### A. Video Objective
Drive B2B merchant sign-ups by highlighting sub-second checkout reliability.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Close-up of a barista's hand and a customer's hand holding a matte-black NFC card.. Sleek white-and-slate compact countertop smart payment terminal with crisp high-contrast OLED screen..

### D. Environment, Physical Geography & Prop Continuity
Warm modern specialty coffee shop marble counter with ceramic espresso cup and soft morning bustle behind.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tabletop 85mm macro-medium push-arc around the terminal, shallow depth of field isolating the OLED screen.

### F. Lighting
Warm morning window key light from left, soft bounce off white marble, crisp screen glow.

### G. Motion, Physics & Action Timing
Customer taps matte-black card smoothly onto the compact terminal reader beside a steaming espresso cup. Screen flashes crisp emerald approval checkmark instantly as barista slides the cup forward with a subtle nod.

### H. Audio
Subtle ceramic cup clink, crisp single high-tech NFC chime, warm ambient espresso steam.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
garbled screen numbers, warped fingers, melted card edges, double hands, watermark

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

- Inspired by Inspired by Square/Stripe merchant spots on YouTube Shorts (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
