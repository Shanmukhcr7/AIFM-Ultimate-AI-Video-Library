# FC-033: The Poplin Dress Shirt Split-Yoke & Mother-of-Pearl Cuff

Category: Fashion and Clothing Advertisements
Subcategory: Classic Shirting & Tailoring
Concept ID: FC-033
Target Audience: Corporate professionals and classic menswear buyers aged 24–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a sunlit apartment dressing room (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` fastens the thick mother-of-pearl wrist button of a crisp sky-blue Egyptian cotton dress shirt (`@PRODUCT_REFERENCE`) and smooths the placket flat.

## Creative Objective

Showcase high-thread-count cotton luster and refined button craftsmanship.

## Why This Concept Works

Every well-dressed buyer inspects collar roll and mother-of-pearl button thickness.

## Visual Hook

Fingertips fasten a thick iridescent mother-of-pearl button smoothly through a crisp sky-blue cotton poplin cuff.

## Required References

- `@PERSON_REFERENCE`: Executive (`@PERSON_REFERENCE`) wearing tailored charcoal trousers in crisp morning light.
- `@PRODUCT_REFERENCE`: Crisp sky-blue 120s two-ply Egyptian cotton poplin dress shirt (`@PRODUCT_REFERENCE`) with thick iridescent mother-of-pearl buttons and neat single-needle side seams.
- `@LOCATION_REFERENCE`: Sunlit architectural marble-and-oak apartment dressing area (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Executive (`@PERSON_REFERENCE`) wearing tailored charcoal trousers in crisp morning light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit architectural marble-and-oak apartment dressing area (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp sky-blue 120s two-ply Egyptian cotton poplin dress shirt (`@PRODUCT_REFERENCE`) with thick iridescent mother-of-pearl buttons and neat single-needle side seams)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` slides the thick mother-of-pearl button cleanly through the stitched wrist buttonhole of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths the crisp sky-blue poplin sleeve cleanly down toward the wrist.

## Main Production Prompt

### A. Video Objective
Showcase high-thread-count cotton luster and refined button craftsmanship.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Executive (`@PERSON_REFERENCE`) wearing tailored charcoal trousers in crisp morning light wearing/styling Crisp sky-blue 120s two-ply Egyptian cotton poplin dress shirt (`@PRODUCT_REFERENCE`) with thick iridescent mother-of-pearl buttons and neat single-needle side seams.

### D. Environment, Physical Geography & Prop Continuity
Sunlit architectural marble-and-oak apartment dressing area (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro-to-medium prime at wrist and chest height, 24fps.

### F. Lighting
Bright crisp morning window sunlight (5100K) catching pearl button iridescence and fine cotton weave.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` slides the thick mother-of-pearl button cleanly through the stitched wrist buttonhole of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths the crisp sky-blue poplin sleeve cleanly down toward the wrist.

### H. Audio
Crisp high-thread-count cotton poplin brush and quiet morning apartment ambiance. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wrinkled sloppy shirt, cheap thin plastic buttons, extra cuffs, or distorted fingers.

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
- **Duration:** 10 seconds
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
