# MH-097: Edo Woodblock Master Pulling Great Wave Color Print

Category: Mythology and Historical Cinematics
Subcategory: Japanese Art History
Concept ID: MH-097
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Art history, Ukiyo-e & craft fans
Recommended Platform: TikTok, Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate 1830s Hokusai-era Japanese woodblock printing craft.

## Visual Hook

Peeling damp handmade washi paper cleanly off inked cherrywood to unveil vibrant Prussian-blue wave crests.

## Creative Objective

Teach crisp tactile paper peel revealing sharp Prussian blue ink transfer.

## Why This Concept Works

Peeling woodblock prints off carved timber never fails to amaze artists.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Edo-period master printer's steady hands rubbing bamboo baren pad briskly across damp washi paper over carved cherrywood.
- `@PRODUCT_REFERENCE` (required): Carved cherrywood block inked deep Prussian blue and crisp cream washi print sheet.
- `@LOCATION_REFERENCE` (required): Sunlit quiet Edo-era wooden printshop floor.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Edo-period master printer's steady hands rubbing bamboo baren pad briskly across damp washi paper over carved cherrywood.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit quiet Edo-era wooden printshop floor.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Carved cherrywood block inked deep Prussian blue and crisp cream washi print sheet.)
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
Master printer presses circular bamboo baren firmly in smooth arcs across damp washi sheet.

Scene 2 (5–10s):
Duration: 5 seconds.
Fingertips peel sheet gently upward revealing razor-sharp deep Prussian blue crest waves.

## Main Production Prompt

### A. Video Objective
Teach crisp tactile paper peel revealing sharp Prussian blue ink transfer.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Edo-period master printer's steady hands rubbing bamboo baren pad briskly across damp washi paper over carved cherrywood.. Carved cherrywood block inked deep Prussian blue and crisp cream washi print sheet..

### D. Environment, Physical Geography & Prop Continuity
Sunlit quiet Edo-era wooden printshop floor.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 85mm tabletop push-in framing circular baren rub and crisp slow paper peel.

### F. Lighting
Warm crisp morning shoji-screen daylight across cedar workshop floor.

### G. Motion, Physics & Action Timing
Master printer presses circular bamboo baren firmly in smooth arcs across damp washi sheet. Fingertips peel sheet gently upward revealing razor-sharp deep Prussian blue crest waves.

### H. Audio
Crisp dry bamboo baren rub whisper, gentle damp paper peel sound, quiet workshop.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern offset printer, smeared muddy ink, extra fingers, watermark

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

- Inspired by Inspired by traditional Edo Ukiyo-e craft documentaries on YouTube (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
