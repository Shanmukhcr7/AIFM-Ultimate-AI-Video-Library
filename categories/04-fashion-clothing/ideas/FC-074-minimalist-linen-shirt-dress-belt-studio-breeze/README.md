# FC-074: The Crisp Navy Linen Shirt-Dress Belt Knot Studio

Category: Fashion and Clothing Advertisements
Subcategory: Womenswear & Daywear
Concept ID: FC-074
Target Audience: Working women and effortless summer shoppers aged 24–55
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside a potted lemon tree in a sunlit courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` threads the matching navy linen belt of a tailored shirt dress (`@PRODUCT_REFERENCE`) cleanly through its brushed-silver D-rings.

## Creative Objective

Showcase crisp dark-navy linen tailoring and adjustable waist-defining ease.

## Why This Concept Works

Dark navy linen with bright lemon-tree accents looks crisp, slimming, and universally wearable.

## Visual Hook

Deep navy European linen catches warm morning sun beside a potted lemon tree—effortless desk-to-dinner polish in one piece.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing minimal tan leather slides and small gold hoops.
- `@PRODUCT_REFERENCE`: Tailored deep-navy mid-calf European linen button-front shirt dress (`@PRODUCT_REFERENCE`) with crisp collar, mother-of-pearl buttons, and matching D-ring waist belt.
- `@LOCATION_REFERENCE`: Sunlit minimalist whitewashed gallery courtyard (`@LOCATION_REFERENCE`) with potted lemon tree.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing minimal tan leather slides and small gold hoops)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist whitewashed gallery courtyard (`@LOCATION_REFERENCE`) with potted lemon tree)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tailored deep-navy mid-calf European linen button-front shirt dress (`@PRODUCT_REFERENCE`) with crisp collar, mother-of-pearl buttons, and matching D-ring waist belt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` steps calmly beside the sunlit lemon tree wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` cinches the matching linen belt smoothly through its silver D-rings and slides hands into the side-seam pockets.

## Main Production Prompt

### A. Video Objective
Showcase crisp dark-navy linen tailoring and adjustable waist-defining ease.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing minimal tan leather slides and small gold hoops wearing/styling Tailored deep-navy mid-calf European linen button-front shirt dress (`@PRODUCT_REFERENCE`) with crisp collar, mother-of-pearl buttons, and matching D-ring waist belt.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist whitewashed gallery courtyard (`@LOCATION_REFERENCE`) with potted lemon tree. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at waist-to-collar framing, 24fps.

### F. Lighting
Bright crisp morning courtyard sunlight (5000K) grazing deep navy linen slub texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` steps calmly beside the sunlit lemon tree wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` cinches the matching linen belt smoothly through its silver D-rings and slides hands into the side-seam pockets.

### H. Audio
Crisp heavyweight navy linen rustle, gentle D-ring metal clink, and peaceful morning courtyard birdsong. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny thin synthetic dress, wrinkled messy hem, extra buttons, or distorted hands.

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
