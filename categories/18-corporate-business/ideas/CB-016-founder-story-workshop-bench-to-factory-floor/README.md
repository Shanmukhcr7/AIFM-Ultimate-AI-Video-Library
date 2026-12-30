# CB-016: Founder Story Workshop Bench to Factory Floor

Category: Corporate and Business Promotions
Subcategory: Founder & Heritage Story
Concept ID: CB-016
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video + Reference-to-Video
Target Audience: B2B buyers, retail distributors, investors
Recommended Platform: LinkedIn, YouTube, About Us Page
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Tell a 10-year company growth arc in 20 seconds using a single object handoff across two environments.

## Visual Hook

Founder places a hand-machined brass prototype onto a wooden bench, matching seamlessly into holding the finished production unit.

## Creative Objective

Humanize an industrial B2B brand while proving scale-up credibility.

## Why This Concept Works

Origin-to-scale match cuts build instant emotional respect with partners and customers.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Same 40-year-old founder in two chapters: rolled-sleeve denim shirt at a wooden bench, then tailored field jacket in a modern plant.
- `@PRODUCT_REFERENCE` (required): A precision brushed-steel industrial valve / mechanical prototype.
- `@LOCATION_REFERENCE` (required): Warm cluttered garage workbench transitioning to a spotless high-ceiling modern manufacturing floor.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Same 40-year-old founder in two chapters: rolled-sleeve denim shirt at a wooden bench, then tailored field jacket in a modern plant.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm cluttered garage workbench transitioning to a spotless high-ceiling modern manufacturing floor.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (A precision brushed-steel industrial valve / mechanical prototype.)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–10s, Scene 2: 10–20s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–10s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (10–20s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–10s):
Duration: 10 seconds.
Founder wipes oil off a prototype valve under a single warm tungsten bulb on a scarred oak workbench.

Scene 2 (10–20s):
Duration: 10 seconds.
Seamless turn reveals the same founder standing proudly beside gleaming CNC machines in a sunlit modern plant.

## Main Production Prompt

### A. Video Objective
Humanize an industrial B2B brand while proving scale-up credibility.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Same 40-year-old founder in two chapters: rolled-sleeve denim shirt at a wooden bench, then tailored field jacket in a modern plant.. A precision brushed-steel industrial valve / mechanical prototype..

### D. Environment, Physical Geography & Prop Continuity
Warm cluttered garage workbench transitioning to a spotless high-ceiling modern manufacturing floor.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Close 50mm arc around the founder's hands on the bench, matching cleanly into a wider dolly pullback on the factory floor.

### F. Lighting
Warm tungsten pendant over wooden garage bench; bright crisp skylight daylight across the modern factory.

### G. Motion, Physics & Action Timing
Founder wipes oil off a prototype valve under a single warm tungsten bulb on a scarred oak workbench. Seamless turn reveals the same founder standing proudly beside gleaming CNC machines in a sunlit modern plant.

### H. Audio
Metal-on-wood clink transitioning into clean humming CNC precision machinery.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
changing founder face between scenes, warped metal parts, extra fingers, flickering lights

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 10s / 10s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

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

- Inspired by Inspired by industrial brand heritage films on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
