# SP-077: The Golden-Hour BMX Dirt Trails Inverted Tabletop

Category: Sports Commercials
Subcategory: Board, Surf & Extreme Sports
Concept ID: SP-077
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: BMX riders and youth action-sport brands aged 14–35
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Above sunlit clay dirt-jump trails (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` boosts cleanly skyward and flattens a matte 20-inch BMX (`@PRODUCT_REFERENCE`) into a crisp sunset tabletop.

## Visual Hook

Pinned cleanly horizontal high above golden pine dust—a classic BMX tabletop hangs weightlessly against sunset sky.

## Creative Objective

Capture timeless dirt-trail flow and style.

## Why This Concept Works

Flat horizontal BMX tabletops silhouetted against sunset sky radiate pure style.

## Required References

- `@PERSON_REFERENCE` (optional/talent): BMX rider (`@PERSON_REFERENCE`) wearing matte helmet and skate shoes laying bike completely flat mid-air
- `@PRODUCT_REFERENCE` (required): Compact matte-black chromoly 20-inch BMX bicycle (`@PRODUCT_REFERENCE`) flattened cleanly into crisp horizontal tabletop
- `@LOCATION_REFERENCE` (required): Sunlit sculpted clay dirt-jump trails (`@LOCATION_REFERENCE`) tucked in golden evening pines
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — BMX rider (`@PERSON_REFERENCE`) wearing matte helmet and skate shoes laying bike completely flat mid-air)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit sculpted clay dirt-jump trails (`@LOCATION_REFERENCE`) tucked in golden evening pines)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact matte-black chromoly 20-inch BMX bicycle (`@PRODUCT_REFERENCE`) flattened cleanly into crisp horizontal tabletop)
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
0–4s: Low 28mm upward shot as `@PERSON_REFERENCE` boosts cleanly off sculpted clay takeoff lip.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, bike flattens cleanly horizontal at peak apex before dipping smoothly toward landing.

## Main Production Prompt

### A. Video Objective
Capture timeless dirt-trail flow and style.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
BMX rider (`@PERSON_REFERENCE`) wearing matte helmet and skate shoes laying bike completely flat mid-air. Compact matte-black chromoly 20-inch BMX bicycle (`@PRODUCT_REFERENCE`) flattened cleanly into crisp horizontal tabletop.

### D. Environment, Physical Geography & Prop Continuity
Sunlit sculpted clay dirt-jump trails (`@LOCATION_REFERENCE`) tucked in golden evening pines. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
28mm wide low-angle looking straight up from takeoff lip toward sunset air, 24fps.

### F. Lighting
Warm 3800K golden sunset backlighting pine dust and floating horizontal bike silhouette.

### G. Motion, Physics & Action Timing
0–4s: Low 28mm upward shot as `@PERSON_REFERENCE` boosts cleanly off sculpted clay takeoff lip. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, bike flattens cleanly horizontal at peak apex before dipping smoothly toward landing.

### H. Audio
Crisp tire dirt roll, silent mid-air hub buzz, and gentle evening pine wind. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid crashing wipeout slam, wobbly oval wheels, extra spokes, or distorted helmet.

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

- Inspired by 2026 BMX dirt trails sunset tabletop TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
