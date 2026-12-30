# FS-061: Ocean Tide Receding to Reveal Sunken Marble Stairs

Category: Fantasy and Science Fiction
Subcategory: Mythic Discovery Fantasy
Concept ID: FS-061
Duration: 15 seconds
Difficulty: Intermediate
Format: Text-to-Video
Target Audience: Fantasy, myth & Atlantis storytellers
Recommended Platform: YouTube, Instagram Reels, Vimeo
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Deliver epic Atlantis-style sunken ruin revelation.

## Visual Hook

Foaming turquoise tide rolling mysteriously backward to unveil glowing wet marble temple stairs beneath the sea.

## Creative Objective

Teach unnatural parting water edge revealing wet carved marble steps.

## Why This Concept Works

Parting oceans uncovering ancient marble stairs trigger instant mythic awe.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A cloaked traveler standing awestruck at wet rocky shore watching foaming sea pull silently back.
- `@PRODUCT_REFERENCE` (required): Barnacle-encrusted ancient white marble steps descending into parted ocean trench.
- `@LOCATION_REFERENCE` (required): Dramatic twilight coastline beneath glowing crescent moon.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A cloaked traveler standing awestruck at wet rocky shore watching foaming sea pull silently back.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dramatic twilight coastline beneath glowing crescent moon.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Barnacle-encrusted ancient white marble steps descending into parted ocean trench.)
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
Cloaked traveler raises glowing crystal lantern over dark churning coastal tide.

Scene 2 (7–15s):
Duration: 8 seconds.
Ocean waves part smoothly left and right unveiling wet barnacle-covered white marble steps descending deep.

## Main Production Prompt

### A. Video Objective
Teach unnatural parting water edge revealing wet carved marble steps.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A cloaked traveler standing awestruck at wet rocky shore watching foaming sea pull silently back.. Barnacle-encrusted ancient white marble steps descending into parted ocean trench..

### D. Environment, Physical Geography & Prop Continuity
Dramatic twilight coastline beneath glowing crescent moon.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Low 24mm shoreline gimbal push following parting surf down wet marble staircase.

### F. Lighting
Cool silver moonlight glinting across wet carved marble and foaming parted water walls.

### G. Motion, Physics & Action Timing
Cloaked traveler raises glowing crystal lantern over dark churning coastal tide. Ocean waves part smoothly left and right unveiling wet barnacle-covered white marble steps descending deep.

### H. Audio
Deep roaring ocean tide pulling backward in eerie harmonic hush, echoing wet footsteps.

### I. Ending
Clean, balanced hero composition at 15s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
chaotic tsunami drowning city, distorted stairs, extra limbs, watermark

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

- Inspired by Inspired by sunken-temple Atlantis concept films on Vimeo (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
