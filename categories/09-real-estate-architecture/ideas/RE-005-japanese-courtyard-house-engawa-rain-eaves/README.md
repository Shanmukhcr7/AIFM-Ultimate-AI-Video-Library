# RE-005: The Minimalist Cedar Engawa Veranda Rain Eaves

Category: Real Estate and Architecture Videos
Subcategory: Regional & Heritage Architecture
Concept ID: RE-005
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Architecture enthusiasts and residential designers aged 25–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a minimalist courtyard house (`@LOCATION_REFERENCE`), steady rain drips rhythmically off deep charred-cedar eaves (`@PRODUCT_REFERENCE`) past a warm dry wooden engawa veranda.

## Visual Hook

Steady silver rain beads off deep cedar eaves—framing a serene tatami interior sheltered calmly from the storm.

## Creative Objective

Showcase climatic intelligence and serene timber craftsmanship.

## Why This Concept Works

Rain sheltered by deep wooden eaves conveys comfort, protection, and craft.

## Required References

- `@PRODUCT_REFERENCE` (required): Deep cantilevered charred-cedar roof eaves (`@PRODUCT_REFERENCE`) shedding steady silver rain droplets along a smooth wooden engawa veranda
- `@LOCATION_REFERENCE` (required): Tranquil minimalist Japanese courtyard residence (`@LOCATION_REFERENCE`) with raked gravel and green moss
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Tranquil minimalist Japanese courtyard residence (`@LOCATION_REFERENCE`) with raked gravel and green moss)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Deep cantilevered charred-cedar roof eaves (`@PRODUCT_REFERENCE`) shedding steady silver rain droplets along a smooth wooden engawa veranda)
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
0–5s: Smooth 35mm walk along dry polished cedar veranda beside falling silver rain curtain.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera pauses gently framing wet emerald moss garden through timber posts.

## Main Production Prompt

### A. Video Objective
Showcase climatic intelligence and serene timber craftsmanship.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Deep cantilevered charred-cedar roof eaves (`@PRODUCT_REFERENCE`) shedding steady silver rain droplets along a smooth wooden engawa veranda.

### D. Environment, Physical Geography & Prop Continuity
Tranquil minimalist Japanese courtyard residence (`@LOCATION_REFERENCE`) with raked gravel and green moss. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime gliding slowly down sheltered wooden engawa corridor, 24fps.

### F. Lighting
Soft overcast 5600K rainlight balanced with warm 3200K interior shoji glow.

### G. Motion, Physics & Action Timing
0–5s: Smooth 35mm walk along dry polished cedar veranda beside falling silver rain curtain. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera pauses gently framing wet emerald moss garden through timber posts.

### H. Audio
Crisp rhythmic rain patter off cedar eaves and gravel garden. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid violent sideways hurricane wind, flooded interior floor, plastic gutters, or flickering rain.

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

- Inspired by 2026 minimalist Japanese engawa rain architecture Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
