# LB-075: The Carved Travertine & Brutalist Bronze Entry

Category: Luxury Brand Commercials
Subcategory: Architectural Collectibles
Concept ID: LB-075
Target Audience: Interior architects and gallery collectors aged 30–65
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a tranquil sunlit villa entryway (`@LOCATION_REFERENCE`), crisp morning shadow stripes graze a cantilevered honed travertine console (`@PRODUCT_REFERENCE`) and solitary dark stoneware branch vase.

## Creative Objective

Show monumental architectural restraint and geological stone texture.

## Why This Concept Works

Minimalist cantilevered stone consoles framed by crisp shadow stripes define architectural luxury.

## Visual Hook

Architectural morning shadow stripes crawl slowly across a cantilevered Roman travertine console and solitary dark stoneware branch.

## Required References

- `@PRODUCT_REFERENCE`: Architectural cantilevered honed Roman travertine console table (`@PRODUCT_REFERENCE`) supporting one hand-thrown dark stoneware branch vase.
- `@LOCATION_REFERENCE`: Sunlit minimalist limestone villa entryway gallery (`@LOCATION_REFERENCE`) with soft morning shadow stripes.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist limestone villa entryway gallery (`@LOCATION_REFERENCE`) with soft morning shadow stripes)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural cantilevered honed Roman travertine console table (`@PRODUCT_REFERENCE`) supporting one hand-thrown dark stoneware branch vase)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 35mm lateral glide across the porous honed-travertine slab edge of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles calmly on the dark stoneware branch vase poised in crisp geometric shadow.

## Main Production Prompt

### A. Video Objective
Show monumental architectural restraint and geological stone texture.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Architectural cantilevered honed Roman travertine console table (`@PRODUCT_REFERENCE`) supporting one hand-thrown dark stoneware branch vase.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist limestone villa entryway gallery (`@LOCATION_REFERENCE`) with soft morning shadow stripes. Fixed spatial positions throughout.

### E. Cinematography
35mm architectural slider moving gently laterally across the entryway, 24fps.

### F. Lighting
Warm crisp morning window light (4800K) casting clean geometric shadow stripes across travertine.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 35mm lateral glide across the porous honed-travertine slab edge of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles calmly on the dark stoneware branch vase poised in crisp geometric shadow.

### H. Audio
Peaceful quiet villa entryway stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cluttered mail piles, plastic key bowls, crooked wall lines, or harsh glare.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
