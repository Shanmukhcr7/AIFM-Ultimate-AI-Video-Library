# SS-031: Stealth Startup Launch Minimalist Flip-Clock Teaser

Category: Startup and SaaS Commercials
Subcategory: Pre-Launch & Waitlist
Concept ID: SS-031
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Tech early adopters, waitlist signups
Recommended Platform: X/Twitter, Instagram Stories, Product Hunt
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Create a high-taste 8-second stealth startup countdown loop for social launch teasers.

## Visual Hook

Tactile mechanical flip-clock snapping cleanly to '00' as a sleek laptop wakes in warm amber light.

## Creative Objective

Build pre-launch hype and waitlist sign-ups without cheesy 3D countdowns.

## Why This Concept Works

Analog mechanical precision feels curated and signals high product taste.

## Required References

- `@PRODUCT_REFERENCE` (required): Classic matte-black mechanical flip-clock flipping crisply from '01' to '00' beside a glowing laptop edge.
- `@LOCATION_REFERENCE` (required): Minimalist warm walnut desk in moody pre-dawn blue light.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist warm walnut desk in moody pre-dawn blue light.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic matte-black mechanical flip-clock flipping crisply from '01' to '00' beside a glowing laptop edge.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
Matte mechanical flip-clock ticks quietly, holding tension on '01'.

Scene 2 (4–8s):
Duration: 4 seconds.
Leaf flips crisply to '00' as the sleek laptop beside it illuminates warmly across the walnut grain.

## Main Production Prompt

### A. Video Objective
Build pre-launch hype and waitlist sign-ups without cheesy 3D countdowns.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Classic matte-black mechanical flip-clock flipping crisply from '01' to '00' beside a glowing laptop edge..

### D. Environment, Physical Geography & Prop Continuity
Minimalist warm walnut desk in moody pre-dawn blue light.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Locked 85mm oblique macro-medium shot on walnut desk.

### F. Lighting
Cool pre-dawn blue window fill contrasted with warm 2700K laptop wake glow.

### G. Motion, Physics & Action Timing
Matte mechanical flip-clock ticks quietly, holding tension on '01'. Leaf flips crisply to '00' as the sleek laptop beside it illuminates warmly across the walnut grain.

### H. Audio
Crisp mechanical flip-card snap, subtle warm low synth wake chord.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
garbled clock numbers, flickering shadows, warped laptop hinge, watermark

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by stealth AI startup launch teasers on X/Twitter (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
