# FG-065: The Muay Thai Heavy Bag Crisp Shin Roundhouse Snap

Category: Fitness and Gym Promotions
Subcategory: Combat, Boxing & HIIT
Concept ID: FG-065
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Kickboxing/Muay Thai studio members aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On clean martial-arts mats (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pivots smoothly on lead foot and whips a crisp Muay Thai roundhouse kick into a tall black leather bag (`@PRODUCT_REFERENCE`).

## Visual Hook

Lead foot pivots cleanly ninety degrees—whipping hip rotation into a thunderous shin snap against tall black leather.

## Creative Objective

Showcase crisp hip-pivot kickboxing mechanics and studio energy.

## Why This Concept Works

Clean pivoting shin kicks deliver visceral visual and audio snap.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Striker (`@PERSON_REFERENCE`) barefoot wearing dark Thai shorts pivoting cleanly on lead ball of foot
- `@PRODUCT_REFERENCE` (required): Tall six-foot matte-black leather banana heavy bag (`@PRODUCT_REFERENCE`) absorbing a crisp hip-turned shin kick
- `@LOCATION_REFERENCE` (required): Clean sunlit martial-arts conditioning mat floor (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Striker (`@PERSON_REFERENCE`) barefoot wearing dark Thai shorts pivoting cleanly on lead ball of foot)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean sunlit martial-arts conditioning mat floor (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tall six-foot matte-black leather banana heavy bag (`@PRODUCT_REFERENCE`) absorbing a crisp hip-turned shin kick)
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
0–4s: Smooth 35mm view as `@PERSON_REFERENCE` steps out and pivots cleanly on lead foot.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, shin whips cleanly into `@PRODUCT_REFERENCE` with heavy thunderous fold.

## Main Production Prompt

### A. Video Objective
Showcase crisp hip-pivot kickboxing mechanics and studio energy.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Striker (`@PERSON_REFERENCE`) barefoot wearing dark Thai shorts pivoting cleanly on lead ball of foot. Tall six-foot matte-black leather banana heavy bag (`@PRODUCT_REFERENCE`) absorbing a crisp hip-turned shin kick.

### D. Environment, Physical Geography & Prop Continuity
Clean sunlit martial-arts conditioning mat floor (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime at hip height framing both foot pivot and bag impact, 24fps.

### F. Lighting
Crisp 4700K side window sunbeam backlighting flying gym dust on impact.

### G. Motion, Physics & Action Timing
0–4s: Smooth 35mm view as `@PERSON_REFERENCE` steps out and pivots cleanly on lead foot. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, shin whips cleanly into `@PRODUCT_REFERENCE` with heavy thunderous fold.

### H. Audio
Crisp explosive leather bag crack and sharp Muay Thai exhale. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid sloppy slapping foot kick, falling balance crash, extra legs, or distorted toes.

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

- Inspired by 2026 Muay Thai heavy bag roundhouse snap TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
