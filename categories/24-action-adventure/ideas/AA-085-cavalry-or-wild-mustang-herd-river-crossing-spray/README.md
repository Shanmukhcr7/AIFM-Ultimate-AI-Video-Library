# AA-085: Wild Mustang Herd Thundering Shallow River Crossing

Category: Action and Adventure
Subcategory: Epic Nature Action
Concept ID: AA-085
Duration: 10 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Western, equestrian & epic cinema fans
Recommended Platform: YouTube, Instagram Reels, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver sweeping epic Western equine power in 10 kinetic seconds.

## Visual Hook

Fifteen wild mustangs charging full-stride across sunlit river shallows bursting silver spray everywhere.

## Creative Objective

Teach synchronized herd gallop physics and backlit river splash.

## Why This Concept Works

Wild horses charging through sunlit shallow rivers remain timeless epic cinema.

## Required References

- `@PRODUCT_REFERENCE` (required): Herd of fifteen muscular wild mustangs splashing furiously across shallow river.
- `@LOCATION_REFERENCE` (required): Sunlit mountain valley gravel river bar at golden morning.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit mountain valley gravel river bar at golden morning.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Herd of fifteen muscular wild mustangs splashing furiously across shallow river.)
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
Lead chestnut stallion plunges boldly into clear shallow river followed tightly by thundering herd.

Scene 2 (5–10s):
Duration: 5 seconds.
Diamond water spray erupts skyward around muscular flanks as mustangs storm toward far bank.

## Main Production Prompt

### A. Video Objective
Teach synchronized herd gallop physics and backlit river splash.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Herd of fifteen muscular wild mustangs splashing furiously across shallow river..

### D. Environment, Physical Geography & Prop Continuity
Sunlit mountain valley gravel river bar at golden morning.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 50mm water-level lateral tracking pacing beside thundering horse hooves.

### F. Lighting
Warm low golden morning sun backlighting explosive silver water spray.

### G. Motion, Physics & Action Timing
Lead chestnut stallion plunges boldly into clear shallow river followed tightly by thundering herd. Diamond water spray erupts skyward around muscular flanks as mustangs storm toward far bank.

### H. Audio
Thunderous unison hoofbeats splashing loudly through shallow water, wild horse snorts.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
mutated six-legged horses, drowning chaos, blurry smudge, watermark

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

- Inspired by Inspired by Western wildlife epic reels on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
