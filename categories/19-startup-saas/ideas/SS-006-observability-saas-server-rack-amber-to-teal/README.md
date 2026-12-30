# SS-006: Cloud Observability Latency Spike Instant Trace

Category: Startup and SaaS Commercials
Subcategory: DevOps & Observability
Concept ID: SS-006
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video + Reference-to-Video
Target Audience: SREs, platform engineering leads
Recommended Platform: LinkedIn, X/Twitter, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show fast root-cause observability without chaotic red-alert panic.

## Visual Hook

One amber trace line glowing cleanly against dark glass, pinpointed in one click to restore calm teal.

## Creative Objective

Attract SRE and platform teams tired of noisy alert fatigue.

## Why This Concept Works

Calm single-click root cause clarity directly hits an engineer's daily pain point.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A calm 33-year-old staff SRE in olive crewneck glancing at a crisp dark telemetry display.
- `@PRODUCT_REFERENCE` (required): Matte monitor showing a single sharp amber spike isolated cleanly and turning steady teal.
- `@LOCATION_REFERENCE` (required): Quiet modern home engineering desk with warm acoustic wood slat wall.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A calm 33-year-old staff SRE in olive crewneck glancing at a crisp dark telemetry display.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet modern home engineering desk with warm acoustic wood slat wall.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte monitor showing a single sharp amber spike isolated cleanly and turning steady teal.)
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
SRE clicks once on a clean isolated amber latency spike on the dark telemetry graph.

Scene 2 (5–10s):
Duration: 5 seconds.
Graph flattens smoothly back to calm steady teal as SRE leans back comfortably.

## Main Production Prompt

### A. Video Objective
Attract SRE and platform teams tired of noisy alert fatigue.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A calm 33-year-old staff SRE in olive crewneck glancing at a crisp dark telemetry display.. Matte monitor showing a single sharp amber spike isolated cleanly and turning steady teal..

### D. Environment, Physical Geography & Prop Continuity
Quiet modern home engineering desk with warm acoustic wood slat wall.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 50mm over-the-shoulder push toward the matte monitor.

### F. Lighting
Warm wood-slat desk lamp bounce balanced with crisp dark-mode monitor glow.

### G. Motion, Physics & Action Timing
SRE clicks once on a clean isolated amber latency spike on the dark telemetry graph. Graph flattens smoothly back to calm steady teal as SRE leans back comfortably.

### H. Audio
Crisp mouse click, subtle calm low chime, quiet home office tone.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
cluttered sci-fi HUD overlays, extra fingers, flickering monitor, watermark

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

- Inspired by Inspired by modern observability SaaS spots on X/Twitter (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
