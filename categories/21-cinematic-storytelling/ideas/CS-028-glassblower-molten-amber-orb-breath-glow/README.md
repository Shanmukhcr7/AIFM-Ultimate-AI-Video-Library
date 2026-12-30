# CS-028: Venetian Glassblower Molten Amber Orb Breath

Category: Cinematic Storytelling
Subcategory: Elemental Craft Cinema
Concept ID: CS-028
Duration: 10 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Art cinema & craft documentary fans
Recommended Platform: Instagram Reels, YouTube Shorts, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate elemental fire-and-breath artistry with radiant self-lit orange glass.

## Visual Hook

Glowing molten honey-orange glass orb expanding smoothly at the tip of human breath.

## Creative Objective

Teach self-luminous molten object lighting on human skin and smoke.

## Why This Concept Works

Molten glass naturally lights a dark room like a living sun.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A focused 45-year-old master glassblower rotating a steel blowpipe calmly with cheeks gently puffed.
- `@PRODUCT_REFERENCE` (required): Luminous glowing molten honey-orange glass sphere expanding smoothly on pipe tip.
- `@LOCATION_REFERENCE` (required): Dark soot-bricked glassblowing hotshop illuminated by furnace glow.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A focused 45-year-old master glassblower rotating a steel blowpipe calmly with cheeks gently puffed.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark soot-bricked glassblowing hotshop illuminated by furnace glow.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Luminous glowing molten honey-orange glass sphere expanding smoothly on pipe tip.)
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
Artisan rolls steel blowpipe steadily while blowing smoothly into glowing molten amber orb.

Scene 2 (5–10s):
Duration: 5 seconds.
Luminous glass bubble expands cleanly into translucent honey gold before cooling slightly.

## Main Production Prompt

### A. Video Objective
Teach self-luminous molten object lighting on human skin and smoke.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A focused 45-year-old master glassblower rotating a steel blowpipe calmly with cheeks gently puffed.. Luminous glowing molten honey-orange glass sphere expanding smoothly on pipe tip..

### D. Environment, Physical Geography & Prop Continuity
Dark soot-bricked glassblowing hotshop illuminated by furnace glow.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Smooth 85mm slow-motion arc from glowing expanding orange orb to artisan's concentrated eyes.

### F. Lighting
Intense warm 2000K molten glass self-illumination against deep matte dark workshop.

### G. Motion, Physics & Action Timing
Artisan rolls steel blowpipe steadily while blowing smoothly into glowing molten amber orb. Luminous glass bubble expands cleanly into translucent honey gold before cooling slightly.

### H. Audio
Deep roaring glass furnace rumble, quiet steady breath rush, gentle hiss.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
shattering flying glass, burned distorted face, extra fingers, watermark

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

- Inspired by Inspired by Murano glassblowing micro-cinema on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
