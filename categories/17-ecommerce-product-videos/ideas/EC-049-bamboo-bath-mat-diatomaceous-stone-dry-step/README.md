# EC-049: The Diatomaceous Earth Stone Bath Mat Instant Dry Footprint

Category: E-commerce Product Videos
Subcategory: Home & Lifestyle Appliances
Concept ID: EC-049
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Clean-home shoppers and minimalist remodelers aged 24–58
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit limestone bathroom floor (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steps wet onto a diatomaceous stone bath mat (`@PRODUCT_REFERENCE`) and lifts away as the dark footprint fades dry.

## Visual Hook

Step out dripping wet onto rigid mineral stone—and watch your dark wet footprint vanish completely dry in five seconds.

## Creative Objective

Prove instant-dry mold-free stone bath mat physics visually.

## Why This Concept Works

Watching wet footprints vanish rapidly from stone mats is viral e-commerce magic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Barefoot wet foot (`@PERSON_REFERENCE`) stepping cleanly onto a matte slate-gray stone bath mat and lifting away
- `@PRODUCT_REFERENCE` (required): Rigid matte mineral diatomaceous earth stone bath mat (`@PRODUCT_REFERENCE`) absorbing wet footprints dry within seconds
- `@LOCATION_REFERENCE` (required): Sunlit minimalist limestone bathroom floor (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Barefoot wet foot (`@PERSON_REFERENCE`) stepping cleanly onto a matte slate-gray stone bath mat and lifting away)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist limestone bathroom floor (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Rigid matte mineral diatomaceous earth stone bath mat (`@PRODUCT_REFERENCE`) absorbing wet footprints dry within seconds)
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
0–4s: Smooth 50mm floor shot as wet `@PERSON_REFERENCE` steps onto `@PRODUCT_REFERENCE` and steps off leaving dark wet print.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, dark damp footprint fades steadily back to uniform dry matte stone.

## Main Production Prompt

### A. Video Objective
Prove instant-dry mold-free stone bath mat physics visually.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Barefoot wet foot (`@PERSON_REFERENCE`) stepping cleanly onto a matte slate-gray stone bath mat and lifting away. Rigid matte mineral diatomaceous earth stone bath mat (`@PRODUCT_REFERENCE`) absorbing wet footprints dry within seconds.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist limestone bathroom floor (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime angled 45 degrees down at stone mat surface, 24fps.

### F. Lighting
Bright crisp 5000K bathroom skylight highlighting wet-to-matte color shift.

### G. Motion, Physics & Action Timing
0–4s: Smooth 50mm floor shot as wet `@PERSON_REFERENCE` steps onto `@PRODUCT_REFERENCE` and steps off leaving dark wet print. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, dark damp footprint fades steadily back to uniform dry matte stone.

### H. Audio
Soft quiet barefoot step-tap in serene sunlit bathroom. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid soggy soaked fabric rag, muddy dirty puddles, extra toes, or distorted feet.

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

- Inspired by 2026 instant-dry diatomaceous stone bath mat TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
