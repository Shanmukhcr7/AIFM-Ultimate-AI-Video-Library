# HT-044: Submerged Shipwreck Corridor Diver Torch Reveal

Category: Horror and Thriller
Subcategory: Deep-Sea Thalassophobia
Concept ID: HT-044
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Diving horror & ocean-thriller fans
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver intense underwater shipwreck exploration dread.

## Visual Hook

Tilted rusted shipwreck corridor swinging softly with underwater current as an old cabin door creaks open.

## Creative Objective

Teach drifting silt particles inside tight dive-torch beam in tilted wreck hallway.

## Why This Concept Works

Tilted flooded shipwreck hallways combine claustrophobia and thalassophobia.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A cautious scuba diver shining bright dive torch through thick silt down tilted sunken ship hallway.
- `@PRODUCT_REFERENCE` (required): Algae-draped rusted steel ship corridor and swinging open cabin door.
- `@LOCATION_REFERENCE` (required): Dark eerie tilted interior of a sunken ocean wreck.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A cautious scuba diver shining bright dive torch through thick silt down tilted sunken ship hallway.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark eerie tilted interior of a sunken ocean wreck.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Algae-draped rusted steel ship corridor and swinging open cabin door.)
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
Diver swims cautiously down algae-draped tilted shipwreck corridor past floating silt dust.

Scene 2 (5–10s):
Duration: 5 seconds.
Dive torch sweeps onto rusted half-open cabin door swinging gently by itself in deep dark current.

## Main Production Prompt

### A. Video Objective
Teach drifting silt particles inside tight dive-torch beam in tilted wreck hallway.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A cautious scuba diver shining bright dive torch through thick silt down tilted sunken ship hallway.. Algae-draped rusted steel ship corridor and swinging open cabin door..

### D. Environment, Physical Geography & Prop Continuity
Dark eerie tilted interior of a sunken ocean wreck.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 24mm tilted Dutch-angle underwater glide advancing behind diver's bright torch beam.

### F. Lighting
Pitch-black murky deep wreck interior cut solely by blinding white dive-torch cone.

### G. Motion, Physics & Action Timing
Diver swims cautiously down algae-draped tilted shipwreck corridor past floating silt dust. Dive torch sweeps onto rusted half-open cabin door swinging gently by itself in deep dark current.

### H. Audio
Slow heavy echoing underwater scuba regulator bubbles, eerie deep metallic wreck groan.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cartoon glowing skeleton monster, bright sunny pool water, extra limbs, watermark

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

- Inspired by Inspired by deep-wreck diving thriller shorts on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
