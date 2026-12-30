# JW-080: The Lightning Ridge Black Opal Electric Harlequin Fire

Category: Jewellery Advertisements
Subcategory: Bridal & Fine Diamonds
Concept ID: JW-080
Duration: 8 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Target Audience: Gemstone collectors and bespoke designers aged 26–65
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On matte black velvet (`@LOCATION_REFERENCE`), a natural Lightning Ridge black opal ring (`@PRODUCT_REFERENCE`) turns slowly under pinpoint light, flashing shifting neon-emerald and crimson play-of-color.

## Visual Hook

Beneath a slow sweeping beam, Lightning Ridge black opal erupts with electric green, violet, and crimson harlequin fire.

## Creative Objective

Showcase living natural play-of-color impossible to fake.

## Why This Concept Works

Turning black opals erupting neon harlequin flashes hold hypnotic viewer retention.

## Required References

- `@PRODUCT_REFERENCE` (required): Natural Australian Lightning Ridge black opal cabochon (`@PRODUCT_REFERENCE`) set in 18K brushed gold flashing vivid neon-emerald, violet, and crimson fire
- `@LOCATION_REFERENCE` (required): Matte midnight-black velvet plinth (`@LOCATION_REFERENCE`) under slow sweeping light
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Matte midnight-black velvet plinth (`@LOCATION_REFERENCE`) under slow sweeping light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Natural Australian Lightning Ridge black opal cabochon (`@PRODUCT_REFERENCE`) set in 18K brushed gold flashing vivid neon-emerald, violet, and crimson fire)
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
0–4s: Tight 100mm macro close-up of dark velvety cabochon dome (`@PRODUCT_REFERENCE`) framed in brushed gold.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow angle sweep ignites shifting electric-emerald, cobalt, and crimson harlequin flashes.

## Main Production Prompt

### A. Video Objective
Showcase living natural play-of-color impossible to fake.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Natural Australian Lightning Ridge black opal cabochon (`@PRODUCT_REFERENCE`) set in 18K brushed gold flashing vivid neon-emerald, violet, and crimson fire.

### D. Environment, Physical Geography & Prop Continuity
Matte midnight-black velvet plinth (`@LOCATION_REFERENCE`) under slow sweeping light. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
100mm macro prime orbiting smoothly 25 degrees around domed cabochon, 24fps.

### F. Lighting
Focused 5000K pinpoint studio beam sweeping slowly across opal dome.

### G. Motion, Physics & Action Timing
0–4s: Tight 100mm macro close-up of dark velvety cabochon dome (`@PRODUCT_REFERENCE`) framed in brushed gold. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, slow angle sweep ignites shifting electric-emerald, cobalt, and crimson harlequin flashes.

### H. Audio
Hushed silent collector salon stillness. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid cheap flat foil plastic sticker, cloudy white milky glass, crooked prongs, or flickering velvet.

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

- Inspired by 2026 Lightning Ridge black opal harlequin fire Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
