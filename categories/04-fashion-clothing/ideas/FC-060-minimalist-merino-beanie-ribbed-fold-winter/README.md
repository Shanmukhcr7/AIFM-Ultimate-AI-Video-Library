# FC-060: The Heavyweight Ribbed Merino Watch Cap Cuff Fold

Category: Fashion and Clothing Advertisements
Subcategory: Winter Accessories & Knitwear
Concept ID: FC-060
Target Audience: Minimalist streetwear & outdoor winter buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing on a frosty morning harbor pier (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls a heavyweight ribbed slate-blue merino watch cap (`@PRODUCT_REFERENCE`) cleanly onto their head and adjusts the neat double cuff.

## Creative Objective

Showcase dense 2x2 rib elasticity and timeless fisherman watch-cap silhouette.

## Why This Concept Works

Watch-cap cuff adjustment is a fast, relatable winter accessory hook.

## Visual Hook

Fingertips adjust a crisp double-turned ribbed merino cuff in chilly harbor morning air—zero itch, pure dense wool loft.

## Required References

- `@PERSON_REFERENCE`: Creator (`@PERSON_REFERENCE`) wearing a clean charcoal wool overcoat.
- `@PRODUCT_REFERENCE`: Heavyweight 2x2 ribbed slate-blue Scottish merino-wool fisherman watch cap beanie (`@PRODUCT_REFERENCE`) with crisp double-turned cuff.
- `@LOCATION_REFERENCE`: Crisp frosty morning outdoor wooden pier (`@LOCATION_REFERENCE`) overlooking misty harbor water.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator (`@PERSON_REFERENCE`) wearing a clean charcoal wool overcoat)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp frosty morning outdoor wooden pier (`@LOCATION_REFERENCE`) overlooking misty harbor water)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavyweight 2x2 ribbed slate-blue Scottish merino-wool fisherman watch cap beanie (`@PRODUCT_REFERENCE`) with crisp double-turned cuff)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Close medium 50mm shot as `@PERSON_REFERENCE` pulls `@PRODUCT_REFERENCE` smoothly down over their hair.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the crisp 2x2 ribbed cuff neatly above the brow and turns calmly toward the misty harbor.

## Main Production Prompt

### A. Video Objective
Showcase dense 2x2 rib elasticity and timeless fisherman watch-cap silhouette.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Creator (`@PERSON_REFERENCE`) wearing a clean charcoal wool overcoat wearing/styling Heavyweight 2x2 ribbed slate-blue Scottish merino-wool fisherman watch cap beanie (`@PRODUCT_REFERENCE`) with crisp double-turned cuff.

### D. Environment, Physical Geography & Prop Continuity
Crisp frosty morning outdoor wooden pier (`@LOCATION_REFERENCE`) overlooking misty harbor water. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at head-and-shoulder framing, 24fps.

### F. Lighting
Cool crisp morning harbor sunlight (5600K) catching dense ribbed slate-blue merino texture.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Close medium 50mm shot as `@PERSON_REFERENCE` pulls `@PRODUCT_REFERENCE` smoothly down over their hair.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the crisp 2x2 ribbed cuff neatly above the brow and turns calmly toward the misty harbor.

### H. Audio
Soft dense wool knit rub and gentle chilly harbor morning breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid floppy giant slouchy beanie, garbled stitched patch logos, shiny acrylic yarn, or distorted fingers.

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
