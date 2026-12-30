# SS-096: Startup Year-One Desk Evolution Match Cut

Category: Startup and SaaS Commercials
Subcategory: Startup Anniversary
Concept ID: SS-096
Duration: 15 seconds
Difficulty: Beginner
Format: Image-to-Video + First-Last-Frame
Target Audience: Customers, investors, early supporters
Recommended Platform: X/Twitter, LinkedIn
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate a startup's first year with a single iconic anchor-object match cut.

## Visual Hook

One chipped ceramic mug staying rock-steady in frame while a tiny bedroom desk morphs into a sunlit studio.

## Creative Objective

Build emotional community loyalty on company anniversary.

## Why This Concept Works

Anchor-object match cuts tell a whole year's grit and growth in 15 seconds.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE — founder at desk in simple tee (Day 1) matching to calm confident studio (Year 1).
- `@PRODUCT_REFERENCE` (required): Identical ceramic coffee mug sitting in exact corner spot while cramped bedroom desk transforms into sunlit team studio.
- `@LOCATION_REFERENCE` (required): Tiny cramped apartment desk transforming seamlessly around the mug into bright sunlit startup loft.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE — founder at desk in simple tee (Day 1) matching to calm confident studio (Year 1).)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Tiny cramped apartment desk transforming seamlessly around the mug into bright sunlit startup loft.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Identical ceramic coffee mug sitting in exact corner spot while cramped bedroom desk transforms into sunlit team studio.)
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
Founder sits alone at tiny cramped desk under warm lamp beside the ceramic mug.

Scene 2 (7–15s):
Duration: 8 seconds.
Clean match cut on the exact mug reveals bright sunlit team studio with humming collaborators behind.

## Main Production Prompt

### A. Video Objective
Build emotional community loyalty on company anniversary.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE — founder at desk in simple tee (Day 1) matching to calm confident studio (Year 1).. Identical ceramic coffee mug sitting in exact corner spot while cramped bedroom desk transforms into sunlit team studio..

### D. Environment, Physical Geography & Prop Continuity
Tiny cramped apartment desk transforming seamlessly around the mug into bright sunlit startup loft.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Matched 50mm desk push-in locked cleanly onto the ceramic mug position.

### F. Lighting
Dim late-night desk lamp in Scene 1; bright cheerful morning loft sunlight in Scene 2.

### G. Motion, Physics & Action Timing
Founder sits alone at tiny cramped desk under warm lamp beside the ceramic mug. Clean match cut on the exact mug reveals bright sunlit team studio with humming collaborators behind.

### H. Audio
Quiet late-night keyboard click transitioning into warm lively morning studio murmur.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
warped shifting mug, inconsistent founder face, flickering walls, watermark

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

- Inspired by Inspired by viral 1-year startup milestone match-cuts on X/Twitter (2025-2026). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
