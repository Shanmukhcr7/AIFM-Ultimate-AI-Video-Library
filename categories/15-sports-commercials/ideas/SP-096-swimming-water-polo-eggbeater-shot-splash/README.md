# SP-096: The Water-Polo High Eggbeater Rise & Whip Shot

Category: Sports Commercials
Subcategory: Track & Olympic Athletics
Concept ID: SP-096
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Aquatic athletes and water-sport teams aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sunlit outdoor competition pool (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` explodes chest-high out of water via eggbeater kick and whips a yellow ball (`@PRODUCT_REFERENCE`) cleanly toward goal.

## Visual Hook

Eggbeater leg power drives shoulders chest-high out of bright blue water—cocking yellow leather for a blistering skip shot.

## Creative Objective

Showcase explosive aquatic leg strength and throwing power.

## Why This Concept Works

Chest-high water-polo rises out of sparkling pools look remarkably powerful.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Water-polo player (`@PERSON_REFERENCE`) wearing numbered cap rising chest-high out of pool cocking throwing arm
- `@PRODUCT_REFERENCE` (required): Textured bright-yellow grippy water-polo ball (`@PRODUCT_REFERENCE`) whipped cleanly from high vertical rise
- `@LOCATION_REFERENCE` (required): Sunlit outdoor Olympic competition swimming pool (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Water-polo player (`@PERSON_REFERENCE`) wearing numbered cap rising chest-high out of pool cocking throwing arm)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor Olympic competition swimming pool (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Textured bright-yellow grippy water-polo ball (`@PRODUCT_REFERENCE`) whipped cleanly from high vertical rise)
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
0–4s: Water-level 50mm shot as `@PERSON_REFERENCE` surges chest-high upward gripping `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, throwing shoulder whips forward firing yellow ball cleanly across pool spray.

## Main Production Prompt

### A. Video Objective
Showcase explosive aquatic leg strength and throwing power.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Water-polo player (`@PERSON_REFERENCE`) wearing numbered cap rising chest-high out of pool cocking throwing arm. Textured bright-yellow grippy water-polo ball (`@PRODUCT_REFERENCE`) whipped cleanly from high vertical rise.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor Olympic competition swimming pool (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
50mm prime at water-surface height tracking explosive rise and whip release, 24fps.

### F. Lighting
Bright 5200K outdoor pool sun sparkling off flying water droplets and yellow ball.

### G. Motion, Physics & Action Timing
0–4s: Water-level 50mm shot as `@PERSON_REFERENCE` surges chest-high upward gripping `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, throwing shoulder whips forward firing yellow ball cleanly across pool spray.

### H. Audio
Crisp churning water explosion, sharp wet leather release pop, and athletic exhale. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid awkward drowning sink, bent rubbery arm, extra balls, or distorted hands.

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

- Inspired by 2026 outdoor pool water-polo rise whip-shot TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
