# VC-086: Trench Coat Catch-In-Air Style Transformation

Category: Social Media Viral Challenges
Subcategory: Creative Transformation & Glow-Up Trends
Concept ID: VC-086
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video
Target Audience: Menswear/womenswear stylists, fashion TikTokers
Recommended Platform: Instagram Reels / TikTok
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Effortless cinematic coat-catch style challenge.

## Visual Hook

Catch a tossed camel trench coat mid-stride and slip both arms in without breaking pace.

## Creative Objective

Keep coat sleeve catch fluid and confident autumn stride natural.

## Why This Concept Works

Smooth mid-stride coat catches feel like effortless movie-star choreography.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE catching tossed camel trench coat smoothly over shoulders mid-stride.
- `@PRODUCT_REFERENCE` (required): Tailored camel wool trench coat gliding cleanly onto shoulders.
- `@LOCATION_REFERENCE` (required): Sunlit autumn tree-lined city avenue @LOCATION_REFERENCE.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE catching tossed camel trench coat smoothly over shoulders mid-stride.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit autumn tree-lined city avenue @LOCATION_REFERENCE.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tailored camel wool trench coat gliding cleanly onto shoulders.)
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
@PERSON_REFERENCE strides calmly in crisp white tee down leaf-strewn avenue.

Scene 2 (5–10s):
Duration: 5 seconds.
Camel trench coat flies cleanly from off-screen; slips arms effortlessly inside smiling.

## Main Production Prompt

### A. Video Objective
Keep coat sleeve catch fluid and confident autumn stride natural.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE catching tossed camel trench coat smoothly over shoulders mid-stride.. Tailored camel wool trench coat gliding cleanly onto shoulders..

### D. Environment, Physical Geography & Prop Continuity
Sunlit autumn tree-lined city avenue @LOCATION_REFERENCE.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm smooth parallel glide tracking effortless coat catch.

### F. Lighting
Warm golden autumn afternoon street sun.

### G. Motion, Physics & Action Timing
@PERSON_REFERENCE strides calmly in crisp white tee down leaf-strewn avenue. Camel trench coat flies cleanly from off-screen; slips arms effortlessly inside smiling.

### H. Audio
Crisp wool coat *WHOOSH*, confident footsteps, stylish upbeat jazz-hop beat.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
tangled twisted coat sleeves, extra arms, blurry face, watermark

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

- Inspired by Inspired by effortless autumn coat-catch fashion Reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
