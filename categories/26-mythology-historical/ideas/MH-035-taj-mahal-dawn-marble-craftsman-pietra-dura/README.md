# MH-035: 17th-Century Agra Artisan Inlaying Carnelian Stone

Category: Mythology and Historical Cinematics
Subcategory: Mughal Craft History
Concept ID: MH-035
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Indian heritage, art & architecture fans
Recommended Platform: Instagram Reels, YouTube Shorts
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Celebrate Mughal Pietra Dura (Parchin Kari) gem-inlay precision.

## Visual Hook

Setting a razor-thin translucent red carnelian petal flush into pure white Makrana marble in morning sun.

## Creative Objective

Teach translucent marble-and-gem macro fit in warm morning dawn light.

## Why This Concept Works

Showing the microscopic gem inlay behind monumental Mughal architecture captivates viewers.

## Required References

- `@PERSON_REFERENCE` (optional/talent): A master 17th-century Mughal stone-inlay artisan's steady hands setting tiny polished red carnelian flower petal into white Makrana marble.
- `@PRODUCT_REFERENCE` (required): Luminous translucent white Makrana marble inlaid neatly with red carnelian and green jade floral vine.
- `@LOCATION_REFERENCE` (required): Sunlit open marble pavilion terrace overlooking misty Yamuna river morning.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — A master 17th-century Mughal stone-inlay artisan's steady hands setting tiny polished red carnelian flower petal into white Makrana marble.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit open marble pavilion terrace overlooking misty Yamuna river morning.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Luminous translucent white Makrana marble inlaid neatly with red carnelian and green jade floral vine.)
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
Artisan's fine tweezers lower delicate curved red carnelian petal gently into carved marble groove.

Scene 2 (5–10s):
Duration: 5 seconds.
Hand polishes surface smoothly flush revealing luminous floral vine gleaming in dawn sunlight.

## Main Production Prompt

### A. Video Objective
Teach translucent marble-and-gem macro fit in warm morning dawn light.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
A master 17th-century Mughal stone-inlay artisan's steady hands setting tiny polished red carnelian flower petal into white Makrana marble.. Luminous translucent white Makrana marble inlaid neatly with red carnelian and green jade floral vine..

### D. Environment, Physical Geography & Prop Continuity
Sunlit open marble pavilion terrace overlooking misty Yamuna river morning.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
Tight 100mm macro push-in onto delicate gem inlay sliding flush into carved white marble.

### F. Lighting
Warm soft pink-gold Agra dawn sun gleaming across polished white marble and red carnelian.

### G. Motion, Physics & Action Timing
Artisan's fine tweezers lower delicate curved red carnelian petal gently into carved marble groove. Hand polishes surface smoothly flush revealing luminous floral vine gleaming in dawn sunlight.

### H. Audio
Delicate stone-on-marble polish whisper, gentle morning Yamuna river breeze.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
modern electric dremel tool, garbled ugly pattern, extra fingers, watermark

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

- Inspired by Inspired by Agra Pietra Dura heritage craft documentaries (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
