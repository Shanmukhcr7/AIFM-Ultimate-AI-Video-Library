# HT-075: Midnight Kitchen Counter Knife Block One Empty Slot

Category: Horror and Thriller
Subcategory: Domestic Thriller
Concept ID: HT-075
Duration: 8 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Scream / domestic thriller fans
Recommended Platform: TikTok, Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Build instant realistic domestic thriller panic with zero gore.

## Visual Hook

Walking into your quiet dark kitchen for a glass of water — noticing the biggest slot in the knife block is empty.

## Creative Objective

Teach tight rack focus from water glass straight onto gaping empty knife-block slot.

## Why This Concept Works

An empty chef-knife slot in a dark kitchen triggers immediate real-world alarm.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A startled homeowner walking into dim kitchen for water freezing mid-step looking at wooden knife block.
- `@PRODUCT_REFERENCE` (required): Wooden kitchen knife block missing the largest center chef-knife slot.
- `@LOCATION_REFERENCE` (required): Quiet moonlit modern kitchen island.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A startled homeowner walking into dim kitchen for water freezing mid-step looking at wooden knife block.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet moonlit modern kitchen island.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wooden kitchen knife block missing the largest center chef-knife slot.)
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
Homeowner fills clear glass quietly at moonlit kitchen sink.

Scene 2 (4–8s):
Duration: 4 seconds.
Eyes dart right to wooden knife block missing the main large blade — and back patio door stands slightly unlocked.

## Main Production Prompt

### A. Video Objective
Teach tight rack focus from water glass straight onto gaping empty knife-block slot.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A startled homeowner walking into dim kitchen for water freezing mid-step looking at wooden knife block.. Wooden kitchen knife block missing the largest center chef-knife slot..

### D. Environment, Physical Geography & Prop Continuity
Quiet moonlit modern kitchen island.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm rack focus from filling water glass onto empty wooden knife-block slot beside back door.

### F. Lighting
Cool blue moonlight pouring over dark granite kitchen island.

### G. Motion, Physics & Action Timing
Homeowner fills clear glass quietly at moonlit kitchen sink. Eyes dart right to wooden knife block missing the main large blade — and back patio door stands slightly unlocked.

### H. Audio
Quiet faucet drip stopping dead, sharp cold gasp, faint outdoor patio gate creak.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
bloody knife dripping gore, distorted faces, extra fingers, watermark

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

- Inspired by Inspired by minimalist domestic-thriller hooks on TikTok (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
