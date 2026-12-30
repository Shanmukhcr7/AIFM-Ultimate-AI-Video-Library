# RH-059: The Brass Emblem Stamp Melting Cleanly Into Crystal Bar Ice

Category: Restaurant and Hotel Promotions
Subcategory: Bars, Lounges & Rooftops
Concept ID: RH-059
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Cocktail bar patrons and hospitality designers aged 23–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a dark walnut cocktail bar (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses a warmed brass emblem stamp cleanly onto a crystal ice cube (`@PRODUCT_REFERENCE`), embossing a crisp geometric crest.

## Visual Hook

A heavy brass emblem kisses crystal-clear ice—steaming softly as a sharp geometric crest melts cleanly into the cube.

## Creative Objective

Show bespoke craft-bar attention to detail.

## Why This Concept Works

Brass ice stamping is tactile, crisp, and effortlessly photogenic.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Bartender's hand (`@PERSON_REFERENCE`) pressing a heavy warmed brass emblem stamp onto crystal ice
- `@PRODUCT_REFERENCE` (required): Flawless crystal-clear hand-cut two-inch ice cube (`@PRODUCT_REFERENCE`) inside a heavy cut-crystal Old Fashioned glass
- `@LOCATION_REFERENCE` (required): Dark polished walnut cocktail bar top (`@LOCATION_REFERENCE`) in moody amber evening light
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from \prompts/character-sheets/\ and \prompts/location/\n- Anchor Scene 2 with \@PREVIOUS_SCENE_LAST_FRAME\ to preserve continuity

## Production Assets Summary

- **Characters Required:** See \prompts/character-sheets/character-sheet.md\n- **Locations Required:** 1 primary location (\@LOCATION_REFERENCE\)
- **Props / Products Required:** \@PRODUCT_REFERENCE\n- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Tight 100mm close-up as warmed brass emblem stamp meets flawless clear ice cube (`@PRODUCT_REFERENCE`).

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, stamp lifts smoothly away, revealing sharp embossed geometric crest inside crystal ice.

## Main Production Prompt

### A. Video Objective
Show bespoke craft-bar attention to detail.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Bartender's hand (`@PERSON_REFERENCE`) pressing a heavy warmed brass emblem stamp onto crystal ice. Flawless crystal-clear hand-cut two-inch ice cube (`@PRODUCT_REFERENCE`) inside a heavy cut-crystal Old Fashioned glass.

### D. Environment, Physical Geography & Prop Continuity
Dark polished walnut cocktail bar top (`@LOCATION_REFERENCE`) in moody amber evening light. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
100mm macro prime locked straight-on at glass rim, 24fps.

### F. Lighting
Warm 3400K bar back-edge light illuminating crystal clarity and faint melt steam.

### G. Motion, Physics & Action Timing
0–4s: Tight 100mm close-up as warmed brass emblem stamp meets flawless clear ice cube (`@PRODUCT_REFERENCE`). 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, stamp lifts smoothly away, revealing sharp embossed geometric crest inside crystal ice.

### H. Audio
Crisp high-pitched brass-on-ice hiss and quiet upscale bar murmur. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid cloudy white cracked ice, garbled unreadable text logos, messy wet puddles, or distorted fingers.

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

- Inspired by 2026 craft cocktail bar brass ice stamp Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
