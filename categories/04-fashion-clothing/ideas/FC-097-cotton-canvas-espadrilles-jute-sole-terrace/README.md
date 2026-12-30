# FC-097: The Hand-Stitched Navy Canvas Espadrille Jute Step

Category: Fashion and Clothing Advertisements
Subcategory: Summer Footwear & Resort
Concept ID: FC-097
Target Audience: Summer travelers and effortless menswear/womenswear buyers aged 20–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking onto a sunlit terracotta tile terrace (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slips barefoot into hand-stitched navy canvas espadrilles (`@PRODUCT_REFERENCE`) beneath rolled white linen trousers.

## Creative Objective

Show breathable braided-jute summer craft and effortless coastal ease.

## Why This Concept Works

Braided golden jute + navy canvas + terracotta tile creates instant Mediterranean summer nostalgia.

## Visual Hook

Low tile-level close-up—braided golden jute soles and hand-stitched navy canvas step smoothly onto warm Mediterranean terracotta.

## Required References

- `@PERSON_REFERENCE`: Traveler's lower legs (`@PERSON_REFERENCE`) wearing rolled crisp white linen trousers.
- `@PRODUCT_REFERENCE`: Traditional Spanish hand-stitched navy organic-cotton canvas espadrilles (`@PRODUCT_REFERENCE`) with braided natural golden jute rope midsole.
- `@LOCATION_REFERENCE`: Warm sunlit terracotta tile villa terrace (`@LOCATION_REFERENCE`) overlooking coastal pines.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler's lower legs (`@PERSON_REFERENCE`) wearing rolled crisp white linen trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit terracotta tile villa terrace (`@LOCATION_REFERENCE`) overlooking coastal pines)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Traditional Spanish hand-stitched navy organic-cotton canvas espadrilles (`@PRODUCT_REFERENCE`) with braided natural golden jute rope midsole)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Low 50mm close-up as `@PERSON_REFERENCE` slides one bare heel cleanly into the soft navy canvas heel of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the braided jute sole plants softly onto warm terracotta tiles before taking one relaxed coastal step.

## Main Production Prompt

### A. Video Objective
Show breathable braided-jute summer craft and effortless coastal ease.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler's lower legs (`@PERSON_REFERENCE`) wearing rolled crisp white linen trousers wearing/styling Traditional Spanish hand-stitched navy organic-cotton canvas espadrilles (`@PRODUCT_REFERENCE`) with braided natural golden jute rope midsole.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit terracotta tile villa terrace (`@LOCATION_REFERENCE`) overlooking coastal pines. Fixed spatial positions throughout.

### E. Cinematography
50mm low terrace-tile angle tracking the step, 24fps.

### F. Lighting
Warm crisp afternoon coastal sunlight (4600K) grazing braided jute rope and terracotta tiles.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Low 50mm close-up as `@PERSON_REFERENCE` slides one bare heel cleanly into the soft navy canvas heel of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the braided jute sole plants softly onto warm terracotta tiles before taking one relaxed coastal step.

### H. Audio
Soft woven jute-on-terracotta step whisper, gentle cotton canvas flex, and warm afternoon coastal breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid clunky plastic foam soles, frayed unraveling rope, extra feet, or distorted ankles.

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

- **Formula:** `[CHARACTER/GARMENT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking garment drape, weave texture, and talent likeness before video generation prevents fabric morphing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Gimbal tracking or smooth motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/garment and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal lookbook variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form editorial fashion & luxury apparel commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
