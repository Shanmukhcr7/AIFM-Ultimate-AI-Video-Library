# EP-055: Humanities & History Degree Rare Archive Study

Category: Educational Promotional Videos
Subcategory: Humanities & Liberal Arts
Concept ID: EP-055
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: History, literature & museum studies applicants
Recommended Platform: Instagram Reels, YouTube
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Show undergraduate access to rare primary archives in liberal arts programs.

## Visual Hook

White cotton gloves cradling a 400-year-old leather volume in hushed afternoon sunbeams.

## Creative Objective

Attract passionate humanities & history applicants.

## Why This Concept Works

Holding real centuries-old history firsthand distinguishes university collections.

## Required References

- `@PERSON_REFERENCE` (optional/talent): History student wearing crisp white archival cotton gloves gently turning a centuries-old illuminated parchment page.
- `@PRODUCT_REFERENCE` (required): Leather-bound historic manuscript resting on a soft foam archival cradle.
- `@LOCATION_REFERENCE` (required): Quiet sunlit university special-collections reading room.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — History student wearing crisp white archival cotton gloves gently turning a centuries-old illuminated parchment page.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit university special-collections reading room.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Leather-bound historic manuscript resting on a soft foam archival cradle.)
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
White-gloved fingers lift a heavy cream parchment edge gently from foam cradle.

Scene 2 (5–10s):
Duration: 5 seconds.
Page settles smoothly revealing rich faded ink calligraphy in soft warm light.

## Main Production Prompt

### A. Video Objective
Attract passionate humanities & history applicants.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
History student wearing crisp white archival cotton gloves gently turning a centuries-old illuminated parchment page.. Leather-bound historic manuscript resting on a soft foam archival cradle..

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit university special-collections reading room.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Slow 85mm push-in at reading-cradle height toward gloved fingertips turning parchment.

### F. Lighting
Soft warm afternoon skylight glancing across textured parchment and gold leaf.

### G. Motion, Physics & Action Timing
White-gloved fingers lift a heavy cream parchment edge gently from foam cradle. Page settles smoothly revealing rich faded ink calligraphy in soft warm light.

### H. Audio
Delicate crisp parchment rustle, deep hushed archive stillness.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
tearing fragile pages, garbled modern font, extra fingers, watermark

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

- Inspired by Inspired by Oxford/university special-collections reels on Instagram & TikTok (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
