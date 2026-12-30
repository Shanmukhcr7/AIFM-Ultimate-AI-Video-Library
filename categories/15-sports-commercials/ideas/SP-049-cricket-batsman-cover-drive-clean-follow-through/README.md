# SP-049: The Crisp English-Willow Straight-Bat Cover Drive

Category: Sports Commercials
Subcategory: Cricket & Heritage Pitch
Concept ID: SP-049
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Cricket players and willow/sportswear buyers across India & Commonwealth aged 14–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit oval cricket crease (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` leans cleanly into the pitch and threads a textbook cover drive off pale English willow (`@PRODUCT_REFERENCE`).

## Visual Hook

Head still, front elbow high—pale English willow meets red leather dead-center with an unmistakable sweet-spot crack.

## Creative Objective

Celebrate textbook cricket batting elegance and willow craftsmanship.

## Why This Concept Works

A textbook high-elbow cover drive is universally worshipped by cricket fans.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Batter (`@PERSON_REFERENCE`) wearing crisp cream whites, dark helmet, and padded gloves leaning smoothly into front-foot stride
- `@PRODUCT_REFERENCE` (required): Hand-pressed pale English-willow cricket bat (`@PRODUCT_REFERENCE`) meeting shiny red leather ball dead-center in sweet spot
- `@LOCATION_REFERENCE` (required): Sunlit lush green oval cricket ground (`@LOCATION_REFERENCE`) in golden afternoon light
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Batter (`@PERSON_REFERENCE`) wearing crisp cream whites, dark helmet, and padded gloves leaning smoothly into front-foot stride)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit lush green oval cricket ground (`@LOCATION_REFERENCE`) in golden afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-pressed pale English-willow cricket bat (`@PRODUCT_REFERENCE`) meeting shiny red leather ball dead-center in sweet spot)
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
0–4s: Smooth 50mm front-quarter view as `@PERSON_REFERENCE` strides gracefully forward head-over-ball.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, pale `@PRODUCT_REFERENCE` strikes crimson ball crisply through cover holding high-elbow pose.

## Main Production Prompt

### A. Video Objective
Celebrate textbook cricket batting elegance and willow craftsmanship.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Batter (`@PERSON_REFERENCE`) wearing crisp cream whites, dark helmet, and padded gloves leaning smoothly into front-foot stride. Hand-pressed pale English-willow cricket bat (`@PRODUCT_REFERENCE`) meeting shiny red leather ball dead-center in sweet spot.

### D. Environment, Physical Geography & Prop Continuity
Sunlit lush green oval cricket ground (`@LOCATION_REFERENCE`) in golden afternoon light. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime angled front-quarter at crease height tracking clean follow-through, 24fps.

### F. Lighting
Warm 4300K late-afternoon sun glowing on pale willow grain and emerald outfield.

### G. Motion, Physics & Action Timing
0–4s: Smooth 50mm front-quarter view as `@PERSON_REFERENCE` strides gracefully forward head-over-ball. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, pale `@PRODUCT_REFERENCE` strikes crimson ball crisply through cover holding high-elbow pose.

### H. Audio
Crisp unmistakable resonant English-willow sweet-spot knock echoing across oval. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid bent rubbery bat blade, awkward cross-batted heave, garbled sponsor decals, or distorted hands.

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

- Inspired by 2026 textbook English-willow cricket cover drive Shorts. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
