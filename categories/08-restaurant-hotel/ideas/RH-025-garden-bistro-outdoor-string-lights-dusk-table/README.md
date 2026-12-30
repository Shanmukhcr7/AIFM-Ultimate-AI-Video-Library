# RH-025: The Enchanted Garden Bistro Warm Bistro Lights Dusk Reveal

Category: Restaurant and Hotel Promotions
Subcategory: Outdoor Dining & Patios
Concept ID: RH-025
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Date-night diners and neighborhood guests aged 22–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a cobblestone courtyard patio (`@LOCATION_REFERENCE`), the camera glides smoothly beneath warm festoon string lights toward an inviting candlelit table (`@PRODUCT_REFERENCE`).

## Visual Hook

Warm festoon bulbs glow overhead like amber fireflies—illuminating candlelit oak tables tucked beneath climbing ivy at dusk.

## Creative Objective

Sell romantic outdoor courtyard atmosphere for evening bookings.

## Why This Concept Works

Warm Edison festoon lights at blue hour reliably evoke cozy evening romance.

## Required References

- `@PRODUCT_REFERENCE` (required): Set rustic olive-wood bistro table (`@PRODUCT_REFERENCE`) with glowing beeswax tapers, linen napkins, and crystal glassware
- `@LOCATION_REFERENCE` (required): Ivy-draped cobblestone courtyard patio (`@LOCATION_REFERENCE`) under a canopy of warm festoon string lights at blue hour
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from \prompts/character-sheets/\ and \prompts/location/\n- Anchor Scene 2 with \@PREVIOUS_SCENE_LAST_FRAME\ to preserve continuity

## Production Assets Summary

- **Characters Required:** See \prompts/character-sheets/character-sheet.md\n- **Locations Required:** 1 primary location (\@LOCATION_REFERENCE\)
- **Props / Products Required:** \@PRODUCT_REFERENCE\n- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–5s):
Duration: 5 seconds.
0–5s: Smooth 35mm forward glide along cobblestone garden aisle beneath softly glowing warm string lights.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles calmly before candlelit table (`@PRODUCT_REFERENCE`) framed by climbing green ivy.

## Main Production Prompt

### A. Video Objective
Sell romantic outdoor courtyard atmosphere for evening bookings.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Set rustic olive-wood bistro table (`@PRODUCT_REFERENCE`) with glowing beeswax tapers, linen napkins, and crystal glassware.

### D. Environment, Physical Geography & Prop Continuity
Ivy-draped cobblestone courtyard patio (`@LOCATION_REFERENCE`) under a canopy of warm festoon string lights at blue hour. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime gliding smoothly down cobblestone aisle toward table, 24fps.

### F. Lighting
Cool 6200K blue-hour sky contrasted with warm 2900K festoon bulbs and candles.

### G. Motion, Physics & Action Timing
0–5s: Smooth 35mm forward glide along cobblestone garden aisle beneath softly glowing warm string lights. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles calmly before candlelit table (`@PRODUCT_REFERENCE`) framed by climbing green ivy.

### H. Audio
Soft distant evening courtyard murmur and gentle clink of glassware. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid harsh white security floodlights, empty plastic patio chairs, garbled chalkboards, or flickering bulbs.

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

- Inspired by 2026 garden bistro courtyard blue-hour Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
