# WE-081: Executive Team Hoisting Crisp White Sail On Retreat Regatta

Category: Wedding and Event Promotions
Subcategory: Corporate Galas, Launches & Awards
Concept ID: WE-081
Duration: 15 seconds
Difficulty: Intermediate
Format: Image-to-Video
Target Audience: Corporate offsite agencies, leadership team coaches
Recommended Platform: LinkedIn / YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Action-oriented corporate team-building offsite showcase.

## Visual Hook

Skip trust falls in hotel basements—nothing aligns a leadership team faster than trimming a mainsail.

## Creative Objective

Deliver dynamic crisp sailcloth tension, clean spray, and collaborative teamwork.

## Why This Concept Works

Active outdoor executive offsites earn high engagement on LinkedIn.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE team lead in navy windbreaker grinning while trimming crisp white mainsail.
- `@PRODUCT_REFERENCE` (required): Sleek 40-foot modern racing sailboat slicing cleanly across sunlit turquoise bay.
- `@LOCATION_REFERENCE` (required): Sparkling coastal bay framed by distant green islands.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE team lead in navy windbreaker grinning while trimming crisp white mainsail.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sparkling coastal bay framed by distant green islands.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek 40-foot modern racing sailboat slicing cleanly across sunlit turquoise bay.)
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
Team members pull crisp white halyard rope smoothly in unison hoisting bright mainsail.

Scene 2 (7–15s):
Duration: 8 seconds.
Sailboat heels gracefully through sparkling spray as @PERSON_REFERENCE laughs steering helm.

## Main Production Prompt

### A. Video Objective
Deliver dynamic crisp sailcloth tension, clean spray, and collaborative teamwork.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE team lead in navy windbreaker grinning while trimming crisp white mainsail.. Sleek 40-foot modern racing sailboat slicing cleanly across sunlit turquoise bay..

### D. Environment, Physical Geography & Prop Continuity
Sparkling coastal bay framed by distant green islands.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm smooth drone glide parallel to leaning white sailboat hull cutting clean spray.

### F. Lighting
Bright crisp coastal afternoon sun sparkling across turquoise water.

### G. Motion, Physics & Action Timing
Team members pull crisp white halyard rope smoothly in unison hoisting bright mainsail. Sailboat heels gracefully through sparkling spray as @PERSON_REFERENCE laughs steering helm.

### H. Audio
Crisp snapping canvas sail, clean bow water splash, joyful team cheer.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
storm capsize danger, distorted boat rigging, extra limbs, watermark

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

- Inspired by Inspired by executive sailing-regatta offsite reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
