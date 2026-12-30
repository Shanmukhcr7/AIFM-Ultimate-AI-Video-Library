# FC-009: The Cream & Sage Suede Retro Runner Asphalt Drop

Category: Fashion and Clothing Advertisements
Subcategory: Sneakers & Streetwear
Concept ID: FC-009
Target Audience: Sneakerheads and everyday streetwear buyers aged 16–38
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Stepping smoothly off a sunlit concrete ledge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` plants fresh cream-and-sage suede retro runners (`@PRODUCT_REFERENCE`) squarely onto clean pavement, flexing the breathable mesh toebox cleanly.

## Creative Objective

Show exact on-foot proportion, pant-hem drape, and multi-material suede/mesh craft.

## Why This Concept Works

Sneaker buyers always ask 'how do they look with wide pants?'; ground-level on-foot drape answers immediately.

## Visual Hook

Low ground-level macro as wide ecru carpenter pants drape cleanly over a fresh cream-and-sage suede retro runner.

## Required References

- `@PERSON_REFERENCE`: Wearer's lower legs (`@PERSON_REFERENCE`) wearing wide-leg washed-ecru cotton carpenter pants.
- `@PRODUCT_REFERENCE`: Retro-runner sneaker (`@PRODUCT_REFERENCE`) crafted in breathable cream open-mesh, pale-sage hairy suede overlays, and sculpted gum-rubber waffle outsole.
- `@LOCATION_REFERENCE`: Sunlit brushed concrete skate-plaza ledge (`@LOCATION_REFERENCE`) in crisp afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Wearer's lower legs (`@PERSON_REFERENCE`) wearing wide-leg washed-ecru cotton carpenter pants)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit brushed concrete skate-plaza ledge (`@LOCATION_REFERENCE`) in crisp afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Retro-runner sneaker (`@PRODUCT_REFERENCE`) crafted in breathable cream open-mesh, pale-sage hairy suede overlays, and sculpted gum-rubber waffle outsole)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Ground-level 50mm shot as `@PRODUCT_REFERENCE` steps smoothly down from the concrete ledge onto sunlit pavement.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer pivots cleanly toward a three-quarter profile showing the sculpted gum outsole and clean ecru pant hem.

## Main Production Prompt

### A. Video Objective
Show exact on-foot proportion, pant-hem drape, and multi-material suede/mesh craft.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Wearer's lower legs (`@PERSON_REFERENCE`) wearing wide-leg washed-ecru cotton carpenter pants wearing/styling Retro-runner sneaker (`@PRODUCT_REFERENCE`) crafted in breathable cream open-mesh, pale-sage hairy suede overlays, and sculpted gum-rubber waffle outsole.

### D. Environment, Physical Geography & Prop Continuity
Sunlit brushed concrete skate-plaza ledge (`@LOCATION_REFERENCE`) in crisp afternoon light. Fixed spatial positions throughout.

### E. Cinematography
50mm ground-level tripod slider panning smoothly beside the sneaker landing, 24fps.

### F. Lighting
Crisp golden afternoon street sunlight (4700K) catching hairy sage suede and cream mesh.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Ground-level 50mm shot as `@PRODUCT_REFERENCE` steps smoothly down from the concrete ledge onto sunlit pavement.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer pivots cleanly toward a three-quarter profile showing the sculpted gum outsole and clean ecru pant hem.

### H. Audio
Crisp rubber sole contact tap on concrete, soft cotton canvas pant swish, and quiet afternoon street air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid melted crooked midsole, garbled tongue logos, extra shoelaces, or distorted feet.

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
