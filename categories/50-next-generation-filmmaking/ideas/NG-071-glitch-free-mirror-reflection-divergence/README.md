# NG-071: Delayed Mirror Reflection

Category: Experimental and Next-Generation AI Filmmaking
Subcategory: Surreal & Poetic Metaphors
Concept ID: NG-071
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Psychological thriller directors and VFX creators
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Execute classic psychological thriller mirror divergence with calm optical realism.

## Visual Hook

Subject turns cleanly away from the sink—yet their mirror reflection stays staring straight ahead.

## Creative Objective

Create chilling short-film hooks and indie thriller trailers.

## Why This Concept Works

Quiet delayed reflections unsettle audiences far deeper than loud jump-scares.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Subject turning away from vintage bathroom mirror while reflection stays watching
- `@PRODUCT_REFERENCE` (required): Subtle 1-second horror/thriller mirror-reflection divergence without cheap gore
- `@LOCATION_REFERENCE` (required): Dimly lit tiled vintage bathroom lit by single cool overhead fluorescent buzz
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Subject turning away from vintage bathroom mirror while reflection stays watching)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dimly lit tiled vintage bathroom lit by single cool overhead fluorescent buzz)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Subtle 1-second horror/thriller mirror-reflection divergence without cheap gore)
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
Subject splashes cold water and looks calmly into tarnished bathroom mirror.

Scene 2 (7–15s):
Duration: 8 seconds.
Real subject turns sharply toward exit door while reflection lingers smiling faintly.

## Main Production Prompt

### A. Video Objective
Create chilling short-film hooks and indie thriller trailers.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Subject turning away from vintage bathroom mirror while reflection stays watching. Subtle 1-second horror/thriller mirror-reflection divergence without cheap gore.

### D. Environment, Physical Geography & Prop Continuity
Dimly lit tiled vintage bathroom lit by single cool overhead fluorescent buzz. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Locked 50mm over-shoulder frame capturing both real head turn and mirror face

### F. Lighting
Moody greenish-slate overhead tungsten bulb casting soft shadows across vintage tile

### G. Motion, Physics & Action Timing
Subject splashes cold water and looks calmly into tarnished bathroom mirror. Real subject turns sharply toward exit door while reflection lingers smiling faintly.

### H. Audio
Slow dripping faucet, faint fluorescent buzz, crisp subtle violin sting.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
mutated monster face, shaky camera, flickering mirror glass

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

- Inspired by Subtle psychological mirror hooks observed on TikTok thriller shorts, 2026-05. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
