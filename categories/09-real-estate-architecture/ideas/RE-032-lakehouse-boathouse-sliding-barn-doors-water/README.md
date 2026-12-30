# RE-032: The Timber Boathouse Sliding Doors Opening to Glassy Lake

Category: Real Estate and Architecture Videos
Subcategory: Modern Luxury Villas
Concept ID: RE-032
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Waterfront property buyers and architectural dreamers aged 28–62
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a timber lakeside boathouse (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rolls oversized cedar doors (`@PRODUCT_REFERENCE`) smoothly apart to unveil glassy golden lake water.

## Visual Hook

Heavy cedar boathouse doors glide apart—framing golden sunrise mist over a mirror-still wooden boat slip.

## Creative Objective

Sell waterfront architectural lifestyle and serene morning ritual.

## Why This Concept Works

Parting boathouse doors onto glassy sunrise water deliver unforgettable payoff.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Owner's hands (`@PERSON_REFERENCE`) gently rolling heavy weathered cedar barn doors apart
- `@PRODUCT_REFERENCE` (required): Oversized custom cedar-and-iron boathouse doors (`@PRODUCT_REFERENCE`) framing a wooden Riva-style runabout floating inside calm slip
- `@LOCATION_REFERENCE` (required): Serene timber-framed lakeside boathouse (`@LOCATION_REFERENCE`) opening straight onto misty golden sunrise lake
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Owner's hands (`@PERSON_REFERENCE`) gently rolling heavy weathered cedar barn doors apart)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Serene timber-framed lakeside boathouse (`@LOCATION_REFERENCE`) opening straight onto misty golden sunrise lake)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Oversized custom cedar-and-iron boathouse doors (`@PRODUCT_REFERENCE`) framing a wooden Riva-style runabout floating inside calm slip)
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
0–5s: Smooth 24mm view as `@PERSON_REFERENCE` slides heavy cedar doors (`@PRODUCT_REFERENCE`) steadily apart.

Scene 2 (5–10s):
Duration: 5 seconds.
5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera glides toward slip opening overlooking misty sunlit lake.

## Main Production Prompt

### A. Video Objective
Sell waterfront architectural lifestyle and serene morning ritual.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Owner's hands (`@PERSON_REFERENCE`) gently rolling heavy weathered cedar barn doors apart. Oversized custom cedar-and-iron boathouse doors (`@PRODUCT_REFERENCE`) framing a wooden Riva-style runabout floating inside calm slip.

### D. Environment, Physical Geography & Prop Continuity
Serene timber-framed lakeside boathouse (`@LOCATION_REFERENCE`) opening straight onto misty golden sunrise lake. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
24mm wide gimbal gliding forward as cedar doors part smoothly, 24fps.

### F. Lighting
Warm 4200K golden sunrise pouring softly across wet timber dock and boat hull.

### G. Motion, Physics & Action Timing
0–5s: Smooth 24mm view as `@PERSON_REFERENCE` slides heavy cedar doors (`@PRODUCT_REFERENCE`) steadily apart. 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera glides toward slip opening overlooking misty sunlit lake.

### H. Audio
Low smooth iron roller rumble and gentle water lap beneath wooden dock. No music.

### I. Ending
Clean, balanced hero composition at 10s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid rusted jamming tracks, murky green sludge water, cluttered lifejackets, or distorted fingers.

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

- Inspired by 2026 timber lakehouse boathouse reveal Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
