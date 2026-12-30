# RE-048: The Jewel-Box Powder Room Carved Onyx Floating Sink

Category: Real Estate and Architecture Videos
Subcategory: Kitchens & Interior Craft
Concept ID: RE-048
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Interior designers and luxury remodelers aged 26–60
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside an intimate dark-limewash powder room (`@LOCATION_REFERENCE`), glowing alabaster sconces illuminate a carved amber-onyx floating sink (`@PRODUCT_REFERENCE`) and brass spout.

## Visual Hook

Warm alabaster sconces wash over a monolithic carved amber-onyx floating basin—turning a compact powder room into art.

## Creative Objective

Showcase high-impact architectural stone craft in small luxury spaces.

## Why This Concept Works

Jewel-box powder rooms consistently earn massive interior design saves.

## Required References

- `@PRODUCT_REFERENCE` (required): Wall-mounted carved amber-veined onyx trough sink (`@PRODUCT_REFERENCE`) with unlacquered brass wall faucet against dark limewash
- `@LOCATION_REFERENCE` (required): Intimate jewel-box luxury powder room (`@LOCATION_REFERENCE`) lit by glowing alabaster wall sconces
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Intimate jewel-box luxury powder room (`@LOCATION_REFERENCE`) lit by glowing alabaster wall sconces)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wall-mounted carved amber-veined onyx trough sink (`@PRODUCT_REFERENCE`) with unlacquered brass wall faucet against dark limewash)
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
0–4s: Smooth 35mm entry glide revealing glowing alabaster sconces and arched brass mirror (`@LOCATION_REFERENCE`).

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles smoothly on dramatic veining of carved onyx `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Showcase high-impact architectural stone craft in small luxury spaces.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Wall-mounted carved amber-veined onyx trough sink (`@PRODUCT_REFERENCE`) with unlacquered brass wall faucet against dark limewash.

### D. Environment, Physical Geography & Prop Continuity
Intimate jewel-box luxury powder room (`@LOCATION_REFERENCE`) lit by glowing alabaster wall sconces. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
35mm prime gliding smoothly toward glowing onyx basin and arched brass mirror, 24fps.

### F. Lighting
Warm 3000K alabaster sconces grazing textured dark limewash and translucent onyx.

### G. Motion, Physics & Action Timing
0–4s: Smooth 35mm entry glide revealing glowing alabaster sconces and arched brass mirror (`@LOCATION_REFERENCE`). 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles smoothly on dramatic veining of carved onyx `@PRODUCT_REFERENCE`.

### H. Audio
Hushed serene residential powder room stillness. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid cluttered soap bottles, harsh white vanity bulbs, plastic chrome faucets, or flickering stone.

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

- Inspired by 2026 jewel-box carved onyx powder room Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
