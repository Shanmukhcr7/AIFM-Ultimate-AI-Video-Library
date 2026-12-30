# MV-022: Calligraphy Ink Brush Steady Stroke

Category: Motivational Videos
Subcategory: Mental Toughness
Concept ID: MV-022
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Mindfulness creators, artists, disciplined focus channels
Recommended Platform: TikTok / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Calm precision under pressure: showing how stillness of mind guides an unwavering bold stroke.

## Visual Hook

One steady exhale guides a loaded black brush across crisp blank rice paper without tremor.

## Creative Objective

Teach crisp ink-saturation bleed on textured paper in calm deliberate motion.

## Why This Concept Works

Slow deliberate mastery stands out vividly against frantic fast-cut feeds.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Calm focused artist (@PERSON_REFERENCE) breathing steadily before lowering ink-loaded brush onto white paper.
- `@PRODUCT_REFERENCE` (required): Traditional bamboo brush gliding smoothly in rich black sumi ink.
- `@LOCATION_REFERENCE` (required): Minimalist sunlit timber studio desk with brass paperweight.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Calm focused artist (@PERSON_REFERENCE) breathing steadily before lowering ink-loaded brush onto white paper.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit timber studio desk with brass paperweight.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Traditional bamboo brush gliding smoothly in rich black sumi ink.)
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
Ink-soaked bristles hover millimeter above pristine textured rice paper.

Scene 2 (5–10s):
Duration: 5 seconds.
Artist exhales quietly and draws one bold sweeping curved stroke with flawless unwavering control.

## Main Production Prompt

### A. Video Objective
Teach crisp ink-saturation bleed on textured paper in calm deliberate motion.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Calm focused artist (@PERSON_REFERENCE) breathing steadily before lowering ink-loaded brush onto white paper.. Traditional bamboo brush gliding smoothly in rich black sumi ink..

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit timber studio desk with brass paperweight.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm macro top-angle glide tracking brush tip flowing smoothly across textured fiber.

### F. Lighting
Soft diffused natural paper-screen daylight highlighting wet ink sheen.

### G. Motion, Physics & Action Timing
Ink-soaked bristles hover millimeter above pristine textured rice paper. Artist exhales quietly and draws one bold sweeping curved stroke with flawless unwavering control.

### H. Audio
Soft bristle glide on crisp textured paper, calm slow exhale, quiet room hush.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
splattering chaotic ink blobs, garbled random English letters, shaky hand tremor, watermark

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

- Inspired by Inspired by zen-focus calligraphy shorts (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
