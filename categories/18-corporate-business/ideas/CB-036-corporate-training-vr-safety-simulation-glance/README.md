# CB-036: Corporate VR Safety Simulation Training Glance

Category: Corporate and Business Promotions
Subcategory: L&D & Corporate Training
Concept ID: CB-036
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video + Reference-to-Video
Target Audience: EHS directors, enterprise HR leaders
Recommended Platform: LinkedIn, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show how enterprise VR prepares field teams safely without risking real-world accidents.

## Visual Hook

Calm decisive hand gesture in a clean training room cutting smoothly to a photorealistic wind-turbine deck view.

## Creative Objective

Sell immersive enterprise L&D training platforms to industrial employers.

## Why This Concept Works

Connecting a calm classroom gesture to an extreme-height environment proves training realism.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A 30-year-old utility technician wearing a sleek white standalone VR headset and crisp company polo.
- `@PRODUCT_REFERENCE` (required): Lightweight matte-white enterprise VR training headset.
- `@LOCATION_REFERENCE` (required): Bright modern corporate training center with soft acoustic panels and glass walls.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A 30-year-old utility technician wearing a sleek white standalone VR headset and crisp company polo.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright modern corporate training center with soft acoustic panels and glass walls.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Lightweight matte-white enterprise VR training headset.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–7s):
Duration: 7 seconds.
Trainee reaches out carefully in a bright training studio, turning a virtual valve with measured precision.

Scene 2 (7–15s):
Duration: 8 seconds.
Smooth transition places the same trainee securely harnessed on a sunlit wind-turbine deck high above green hills.

## Main Production Prompt

### A. Video Objective
Sell immersive enterprise L&D training platforms to industrial employers.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A 30-year-old utility technician wearing a sleek white standalone VR headset and crisp company polo.. Lightweight matte-white enterprise VR training headset..

### D. Environment, Physical Geography & Prop Continuity
Bright modern corporate training center with soft acoustic panels and glass walls.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Medium 50mm arc around the trainee transitioning into a sweeping crisp wide shot.

### F. Lighting
Clean indoor daylight in Scene 1; crisp sunlit sky and white turbine steel in Scene 2.

### G. Motion, Physics & Action Timing
Trainee reaches out carefully in a bright training studio, turning a virtual valve with measured precision. Smooth transition places the same trainee securely harnessed on a sunlit wind-turbine deck high above green hills.

### H. Audio
Quiet indoor studio tone transitioning cleanly into crisp high-altitude breeze and metallic latch click.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped VR headset strap, extra fingers, dizzying motion blur, inconsistent face

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 7s / 8s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by enterprise XR training case studies on LinkedIn (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
