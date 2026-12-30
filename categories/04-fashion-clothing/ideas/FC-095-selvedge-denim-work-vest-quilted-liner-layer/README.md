# FC-095: The Quilted Indigo Ripstop Liner Vest Layering

Category: Fashion and Clothing Advertisements
Subcategory: Gorpcore & Workwear Layering
Concept ID: FC-095
Target Audience: Streetwear & Japanese-workwear buyers aged 20–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in a sunlit coffee courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` buttons a collarless onion-quilted indigo ripstop liner vest (`@PRODUCT_REFERENCE`) smoothly over a heavyweight cream waffle thermal.

## Creative Objective

Show Japanese-inspired onion-quilt geometry and effortless collarless layering.

## Why This Concept Works

Collarless onion-quilted liner vests over cream waffle knits are a cult Japanese-workwear staple.

## Visual Hook

Fingertips fasten matte corozo buttons down an onion-quilted indigo ripstop liner vest layered cleanly over cream waffle knit.

## Required References

- `@PERSON_REFERENCE`: Creator (`@PERSON_REFERENCE`) wearing a clean heavyweight cream waffle-knit thermal shirt.
- `@PRODUCT_REFERENCE`: Collarless onion-quilted indigo-dyed cotton-ripstop liner vest (`@PRODUCT_REFERENCE`) with matte corozo buttons and curved patch pockets.
- `@LOCATION_REFERENCE`: Sunlit concrete-and-cedar urban coffee courtyard (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator (`@PERSON_REFERENCE`) wearing a clean heavyweight cream waffle-knit thermal shirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit concrete-and-cedar urban coffee courtyard (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Collarless onion-quilted indigo-dyed cotton-ripstop liner vest (`@PRODUCT_REFERENCE`) with matte corozo buttons and curved patch pockets)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up framing the crisp onion-quilt stitch pattern and indigo ripstop texture of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` fastens the middle matte corozo button cleanly and slips hands into the curved patch pockets.

## Main Production Prompt

### A. Video Objective
Show Japanese-inspired onion-quilt geometry and effortless collarless layering.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Creator (`@PERSON_REFERENCE`) wearing a clean heavyweight cream waffle-knit thermal shirt wearing/styling Collarless onion-quilted indigo-dyed cotton-ripstop liner vest (`@PRODUCT_REFERENCE`) with matte corozo buttons and curved patch pockets.

### D. Environment, Physical Geography & Prop Continuity
Sunlit concrete-and-cedar urban coffee courtyard (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at chest height, 24fps, crisp quilt-stitch focus.

### F. Lighting
Warm crisp morning courtyard sunlight (4800K) sculpting undulating onion-quilt puffs.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up framing the crisp onion-quilt stitch pattern and indigo ripstop texture of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` fastens the middle matte corozo button cleanly and slips hands into the curved patch pockets.

### H. Audio
Soft dry cotton ripstop quilt rustle, subtle corozo button tap, and quiet morning courtyard air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid puffy shiny ski vest, crooked wavy quilt lines, extra pockets, or distorted fingers.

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
