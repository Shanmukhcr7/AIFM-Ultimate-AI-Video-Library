# SP-086: The Pole Vault Fiberglass Recoil & Vertical Inversion

Category: Sports Commercials
Subcategory: Track & Olympic Athletics
Concept ID: SP-086
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Track athletes and Olympic sport fans aged 16–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit stadium vault apron (`@LOCATION_REFERENCE`), a bending fiberglass pole (`@PRODUCT_REFERENCE`) recoils straight, catapulting `@PERSON_REFERENCE` cleanly over the high crossbar.

## Visual Hook

Bent nearly double in raw stored energy, fiberglass snaps straight—catapulting an inverted vaulter eighteen feet skyward.

## Creative Objective

Showcase dramatic elastic pole energy transfer and aerial inversion.

## Why This Concept Works

Fiberglass pole recoil catapults athletes into breathtaking vertical flight.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Pole vaulter (`@PERSON_REFERENCE`) wearing sleek speed suit extending inverted straight upward
- `@PRODUCT_REFERENCE` (required): Bending fiberglass vaulting pole (`@PRODUCT_REFERENCE`) snapping straight to catapult vaulter cleanly over high crossbar
- `@LOCATION_REFERENCE` (required): Sunlit outdoor athletics stadium vaulting apron (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pole vaulter (`@PERSON_REFERENCE`) wearing sleek speed suit extending inverted straight upward)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor athletics stadium vaulting apron (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bending fiberglass vaulting pole (`@PRODUCT_REFERENCE`) snapping straight to catapult vaulter cleanly over high crossbar)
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
0–4s: Smooth 35mm upward shot as deeply bent `@PRODUCT_REFERENCE` recoils straight beneath `@PERSON_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, vaulter turns cleanly and clears high crossbar into open sky.

## Main Production Prompt

### A. Video Objective
Showcase dramatic elastic pole energy transfer and aerial inversion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Pole vaulter (`@PERSON_REFERENCE`) wearing sleek speed suit extending inverted straight upward. Bending fiberglass vaulting pole (`@PRODUCT_REFERENCE`) snapping straight to catapult vaulter cleanly over high crossbar.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor athletics stadium vaulting apron (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime tilting rapidly upward tracking fiberglass recoil over high crossbar, 24fps.

### F. Lighting
Crisp 4800K afternoon stadium sunlight gleaming off bending pole and clear sky.

### G. Motion, Physics & Action Timing
0–4s: Smooth 35mm upward shot as deeply bent `@PRODUCT_REFERENCE` recoils straight beneath `@PERSON_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, vaulter turns cleanly and clears high crossbar into open sky.

### H. Audio
Crisp fiberglass flex whoosh and rushing stadium wind above bar. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid snapping broken splintered pole, crashing into upright standards, extra limbs, or distorted anatomy.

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

- Inspired by 2026 Olympic pole vault fiberglass recoil Shorts. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
