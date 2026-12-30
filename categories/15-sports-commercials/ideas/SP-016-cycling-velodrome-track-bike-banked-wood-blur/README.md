# SP-016: The Indoor Wooden Velodrome Fixed-Gear Banked Blur

Category: Sports Commercials
Subcategory: Motorsport & Speed
Concept ID: SP-016
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Track cyclists and speed-sport fans aged 18–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a steep 45-degree banked wooden velodrome (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tucks razor-low on a carbon disc-wheel track bike (`@PRODUCT_REFERENCE`) sweeping through the turn.

## Visual Hook

At forty miles an hour on steep Siberian pine banking, a rear carbon disc wheel hums like a jet turbine.

## Creative Objective

Showcase pure aerodynamic speed and geometric timber banking.

## Why This Concept Works

Steep timber velodrome curves create thrilling diagonal framing.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Track sprinter (`@PERSON_REFERENCE`) tucked low in aero skinsuit and visor helmet
- `@PRODUCT_REFERENCE` (required): Sleek matte carbon fixed-gear track bike with rear disc wheel (`@PRODUCT_REFERENCE`) leaning sharply on Siberian pine planks
- `@LOCATION_REFERENCE` (required): Steep 45-degree banked indoor timber velodrome track (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Track sprinter (`@PERSON_REFERENCE`) tucked low in aero skinsuit and visor helmet)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Steep 45-degree banked indoor timber velodrome track (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte carbon fixed-gear track bike with rear disc wheel (`@PRODUCT_REFERENCE`) leaning sharply on Siberian pine planks)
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
0–4s: Tight 35mm angled view of steep varnished Siberian pine banking (`@LOCATION_REFERENCE`).

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, aero `@PERSON_REFERENCE` and `@PRODUCT_REFERENCE` slice cleanly through frame at 45-degree lean.

## Main Production Prompt

### A. Video Objective
Showcase pure aerodynamic speed and geometric timber banking.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Track sprinter (`@PERSON_REFERENCE`) tucked low in aero skinsuit and visor helmet. Sleek matte carbon fixed-gear track bike with rear disc wheel (`@PRODUCT_REFERENCE`) leaning sharply on Siberian pine planks.

### D. Environment, Physical Geography & Prop Continuity
Steep 45-degree banked indoor timber velodrome track (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime panning smoothly with high-speed banked pass, 24fps.

### F. Lighting
Crisp 5000K overhead arena spots streaking smoothly across varnished pine planks.

### G. Motion, Physics & Action Timing
0–4s: Tight 35mm angled view of steep varnished Siberian pine banking (`@LOCATION_REFERENCE`). 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, aero `@PERSON_REFERENCE` and `@PRODUCT_REFERENCE` slice cleanly through frame at 45-degree lean.

### H. Audio
Crisp resonant carbon disc-wheel whoosh echoing off wooden bowl. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid wobbly oval wheels, detached handlebars, garbled race numbers, or distorted helmet.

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

- Inspired by 2026 indoor wooden velodrome disc-wheel speed Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
