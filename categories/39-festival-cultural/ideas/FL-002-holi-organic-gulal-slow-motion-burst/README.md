# FL-002: Organic Flower Gulal Burst In Morning Sunlight

Category: Festival and Cultural Celebrations
Subcategory: Spring Color Celebrations
Concept ID: FL-002
Duration: 10 seconds
Difficulty: Beginner
Format: Image-to-Video
Target Audience: Festival photographers, eco-dye makers, youth brands
Recommended Platform: TikTok / Instagram Reels
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

High-speed backlit color cloud portrait celebrating eco-friendly Holi.

## Visual Hook

100% flower-petal gulal catches golden morning sunbeams in slow motion—pure joy without synthetic grit.

## Creative Objective

Showcase crisp slow-motion particle realism and joyful festival energy.

## Why This Concept Works

Backlit crimson and saffron powder explosions hook viewers in frame one.

## Required References

- `@PERSON_REFERENCE` (optional/talent): @PERSON_REFERENCE in crisp white linen kurta laughing joyfully amidst billowing saffron-and-rose powder.
- `@PRODUCT_REFERENCE` (required): Fine organic marigold-and-hibiscus gulal powder clouds suspended in sunlight.
- `@LOCATION_REFERENCE` (required): Sunlit whitewashed Mathura courtyard framed by carved stone arches.
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — @PERSON_REFERENCE in crisp white linen kurta laughing joyfully amidst billowing saffron-and-rose powder.)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit whitewashed Mathura courtyard framed by carved stone arches.)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fine organic marigold-and-hibiscus gulal powder clouds suspended in sunlight.)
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
Hands clap upward releasing bright clouds of saffron marigold and rose-pink gulal.

Scene 2 (5–10s):
Duration: 5 seconds.
@PERSON_REFERENCE spins laughing cleanly as silky color particles sparkle in sunbeams.

## Main Production Prompt

### A. Video Objective
Showcase crisp slow-motion particle realism and joyful festival energy.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
@PERSON_REFERENCE in crisp white linen kurta laughing joyfully amidst billowing saffron-and-rose powder.. Fine organic marigold-and-hibiscus gulal powder clouds suspended in sunlight..

### D. Environment, Physical Geography & Prop Continuity
Sunlit whitewashed Mathura courtyard framed by carved stone arches.. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
85mm 120fps slow-motion orbit circling @PERSON_REFERENCE as powder billows.

### F. Lighting
Bright crisp morning backlight turning airborne gulal clouds translucent gold and magenta.

### G. Motion, Physics & Action Timing
Hands clap upward releasing bright clouds of saffron marigold and rose-pink gulal. @PERSON_REFERENCE spins laughing cleanly as silky color particles sparkle in sunbeams.

### H. Audio
Crisp muffled *POOF* of powder burst, joyful laughter, rhythmic dholak beat.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
muddy grey sludge, robotic frozen hair, extra limbs, watermark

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

- Inspired by Inspired by slow-motion eco-Holi courtyard reels (2025). (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
