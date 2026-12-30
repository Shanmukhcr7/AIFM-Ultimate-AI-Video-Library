# JW-046: The Diamond Cutter Cast-Iron Scaife Polishing Wheel

Category: Jewellery Advertisements
Subcategory: Artisan Bench & Craft
Concept ID: JW-046
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Gemology students and ethical diamond buyers aged 22–58
Recommended Platform: TikTok / Instagram Reels (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At an Antwerp-style cutting bench (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lowers a precision brass tang (`@PRODUCT_REFERENCE`) holding a diamond cleanly onto the spinning cast-iron scaife.

## Visual Hook

Only diamond can cut diamond—a brass tang locks exact 40.75-degree pavilion angles onto a spinning diamond-charged iron wheel.

## Creative Objective

Educate buyers on optical angle precision behind diamond brilliance.

## Why This Concept Works

Behind-the-scenes diamond faceting explains why cut quality drives sparkle.

## Required References

- `@PERSON_REFERENCE` (optional/talent): Master diamond polisher's hand (`@PERSON_REFERENCE`) steadying brass tang dop arm onto spinning steel disc
- `@PRODUCT_REFERENCE` (required): Precision brass mechanical faceting tang (`@PRODUCT_REFERENCE`) holding a sparkling diamond pavilion flat onto spinning cast-iron scaife
- `@LOCATION_REFERENCE` (required): Clean sunlit Antwerp-style diamond-cutting workshop (`@LOCATION_REFERENCE`)
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Master diamond polisher's hand (`@PERSON_REFERENCE`) steadying brass tang dop arm onto spinning steel disc)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean sunlit Antwerp-style diamond-cutting workshop (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Precision brass mechanical faceting tang (`@PRODUCT_REFERENCE`) holding a sparkling diamond pavilion flat onto spinning cast-iron scaife)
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
0–4s: Tight 100mm close-up of spinning matte steel scaife (`@LOCATION_REFERENCE`).

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sets brass `@PRODUCT_REFERENCE` tang smoothly down to polish crisp pavilion facet.

## Main Production Prompt

### A. Video Objective
Educate buyers on optical angle precision behind diamond brilliance.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Master diamond polisher's hand (`@PERSON_REFERENCE`) steadying brass tang dop arm onto spinning steel disc. Precision brass mechanical faceting tang (`@PRODUCT_REFERENCE`) holding a sparkling diamond pavilion flat onto spinning cast-iron scaife.

### D. Environment, Physical Geography & Prop Continuity
Clean sunlit Antwerp-style diamond-cutting workshop (`@LOCATION_REFERENCE`). Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
100mm macro prime locked low at spinning scaife surface level, 24fps.

### F. Lighting
Crisp 5200K daylight bench lamp glinting off brushed brass tang and spinning steel.

### G. Motion, Physics & Action Timing
0–4s: Tight 100mm close-up of spinning matte steel scaife (`@LOCATION_REFERENCE`). 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sets brass `@PRODUCT_REFERENCE` tang smoothly down to polish crisp pavilion facet.

### H. Audio
Crisp high-speed smooth spinning disc whisper and subtle metal-touch hiss. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid giant fake welding sparks flying everywhere, shaky wobbling wheel, extra fingers, or distorted tools.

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

- Inspired by 2026 Antwerp diamond scaife faceting craft TikTok. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
