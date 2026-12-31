# PI-065: Personalized Host Intro Cutting To Guest Field Location

Category: Podcast and Interview Videos
Subcategory: Outdoor & Walk-And-Talks
Concept ID: PI-065
Duration: 20 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Documentary podcasters, AIFM students
Recommended Platform: YouTube Shorts / LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Two-scene hybrid studio-to-field documentary podcast template.

## Visual Hook

Open in your warm podcast studio, then cut straight onto the field where the guest builds.

## Creative Objective

Maintain @PERSON_REFERENCE likeness cleanly across studio and sunlit outdoor location.

## Why This Concept Works

Hybrid studio-to-field storytelling makes indie podcasts feel like mini-documentaries.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE host in studio intro transitioning cleanly to @LOCATION_REFERENCE field interview.
- `@PRODUCT_REFERENCE` (required): Studio broadcast mic in Scene 1 transitioning to wireless field lapel mic in Scene 2.
- `@LOCATION_REFERENCE` (required): Warm studio @LOCATION_REFERENCE transitioning to sunlit outdoor field workshop.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE host in studio intro transitioning cleanly to @LOCATION_REFERENCE field interview.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm studio @LOCATION_REFERENCE transitioning to sunlit outdoor field workshop.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Studio broadcast mic in Scene 1 transitioning to wireless field lapel mic in Scene 2.)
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
@PERSON_REFERENCE introduces guest story crisply beside warm studio broadcast mic.

Scene 2 (10–20s):
Duration: 10 seconds.
Cut reveals @PERSON_REFERENCE walking outdoors at @LOCATION_REFERENCE interviewing guest live.

## Main Production Prompt

### A. Video Objective
Maintain @PERSON_REFERENCE likeness cleanly across studio and sunlit outdoor location.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE host in studio intro transitioning cleanly to @LOCATION_REFERENCE field interview.. Studio broadcast mic in Scene 1 transitioning to wireless field lapel mic in Scene 2..

### D. Environment, Physical Geography & Prop Continuity
Warm studio @LOCATION_REFERENCE transitioning to sunlit outdoor field workshop.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm studio push-in cutting cleanly to 35mm sunlit outdoor walk-and-talk.

### F. Lighting
Warm indoor studio tungsten transitioning cleanly to crisp afternoon outdoor sun.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE introduces guest story crisply beside warm studio broadcast mic. Cut reveals @PERSON_REFERENCE walking outdoors at @LOCATION_REFERENCE interviewing guest live.

### H. Audio
@VOICE_REFERENCE seamless studio-to-field narrative voiceover.

### I. Ending
Clean, balanced hero composition at 20s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
jarring mismatched identity, sudden robotic face shift, extra limbs, watermark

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

- Inspired by Inspired by AIFM multi-location documentary podcast workflows (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
