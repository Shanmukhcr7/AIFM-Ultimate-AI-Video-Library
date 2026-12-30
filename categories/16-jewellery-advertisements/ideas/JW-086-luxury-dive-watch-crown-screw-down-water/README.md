# JW-086: The Titanium Diver Screw-Down Crown Lock Before Dive

Category: Jewellery Advertisements
Subcategory: Luxury Watches & Horology
Concept ID: JW-086
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Tool-watch enthusiasts and marine explorers aged 24–60
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit dive-boat gunwale (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` screws down the knurled titanium crown of a mechanical dive watch (`@PRODUCT_REFERENCE`) tightly before entering turquoise water.

## Visual Hook

Fingertips press and screw the knurled titanium crown firmly flush—sealing 300 meters of pressure resistance before rolling overboard.

## Creative Objective

Show authentic mechanical dive-watch prep and rugged utility.

## Why This Concept Works

Screwing down a knurled dive-watch crown on a boat deck radiates real adventure.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Diver's fingertips (`@PERSON_REFERENCE`) wearing black neoprene wetsuit sleeve screwing down a knurled titanium watch crown
- `@PRODUCT_REFERENCE` (required): Brushed titanium mechanical dive watch (`@PRODUCT_REFERENCE`) with knurled screw-down crown and crisp elapsed-time bezel
- `@LOCATION_REFERENCE` (required): Sunlit teak dive-boat gunwale (`@LOCATION_REFERENCE`) beside sparkling turquoise ocean
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Diver's fingertips (`@PERSON_REFERENCE`) wearing black neoprene wetsuit sleeve screwing down a knurled titanium watch crown)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit teak dive-boat gunwale (`@LOCATION_REFERENCE`) beside sparkling turquoise ocean)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Brushed titanium mechanical dive watch (`@PRODUCT_REFERENCE`) with knurled screw-down crown and crisp elapsed-time bezel)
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
0–4s: Tight 100mm close-up as `@PERSON_REFERENCE` turns unidirectional bezel cleanly to 12 o'clock.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, fingertips press and screw knurled crown firmly flush against `@PRODUCT_REFERENCE` case.

## Main Production Prompt

### A. Video Objective
Show authentic mechanical dive-watch prep and rugged utility.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Diver's fingertips (`@PERSON_REFERENCE`) wearing black neoprene wetsuit sleeve screwing down a knurled titanium watch crown. Brushed titanium mechanical dive watch (`@PRODUCT_REFERENCE`) with knurled screw-down crown and crisp elapsed-time bezel.

### D. Environment, Physical Geography & Prop Continuity
Sunlit teak dive-boat gunwale (`@LOCATION_REFERENCE`) beside sparkling turquoise ocean. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
100mm macro prime at wrist height against blurred turquoise water, 24fps.

### F. Lighting
Bright crisp 5200K marine sunlight gleaming off brushed titanium and water.

### G. Motion, Physics & Action Timing
0–4s: Tight 100mm close-up as `@PERSON_REFERENCE` turns unidirectional bezel cleanly to 12 o'clock. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, fingertips press and screw knurled crown firmly flush against `@PRODUCT_REFERENCE` case.

### H. Audio
Crisp mechanical bezel ratchet clicks followed by solid screw-down crown lock and soft ocean surf. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid foggy dial glass, garbled gibberish dial text, plastic toy casing, or distorted fingers.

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

- Inspired by 2026 titanium dive watch boat-deck bezel click TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
