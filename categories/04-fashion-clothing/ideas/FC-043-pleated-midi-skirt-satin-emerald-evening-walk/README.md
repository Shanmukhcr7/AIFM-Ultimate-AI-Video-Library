# FC-043: The Knife-Pleated Emerald Satin Skirt Evening Motion

Category: Fashion and Clothing Advertisements
Subcategory: Womenswear & Evening Separates
Concept ID: FC-043
Target Audience: Eveningwear & cocktail shoppers aged 22–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking gracefully across a warm-lit marble lobby (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` showcases the hypnotic accordion ripple of a knife-pleated deep-emerald satin midi skirt (`@PRODUCT_REFERENCE`) paired with a black cashmere knit.

## Creative Objective

Show crisp pleat retention and luminous emerald satin movement.

## Why This Concept Works

Knife-pleated satin skirts create mesmerizing optical rhythm in slow walking shots.

## Visual Hook

Waist-to-ankle tracking shot—razor-sharp emerald satin knife pleats fan open and ripple like liquid emerald with every step.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a fitted black cashmere mock-neck sweater and minimal ankle-strap heels.
- `@PRODUCT_REFERENCE`: Razor-sharp knife-pleated deep-emerald satin midi skirt (`@PRODUCT_REFERENCE`) shimmering fluidly with rhythmic accordion movement.
- `@LOCATION_REFERENCE`: Warm evening marble hotel lobby gallery (`@LOCATION_REFERENCE`) with soft recessed chandelier bounce light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a fitted black cashmere mock-neck sweater and minimal ankle-strap heels)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening marble hotel lobby gallery (`@LOCATION_REFERENCE`) with soft recessed chandelier bounce light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Razor-sharp knife-pleated deep-emerald satin midi skirt (`@PRODUCT_REFERENCE`) shimmering fluidly with rhythmic accordion movement)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm waist-to-heel tracking shot as `@PERSON_REFERENCE` strides calmly across polished marble, fanning the crisp emerald pleats of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pivots smoothly to face the warm marble colonnade as the pleated skirt settles into sharp vertical lines.

## Main Production Prompt

### A. Video Objective
Show crisp pleat retention and luminous emerald satin movement.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a fitted black cashmere mock-neck sweater and minimal ankle-strap heels wearing/styling Razor-sharp knife-pleated deep-emerald satin midi skirt (`@PRODUCT_REFERENCE`) shimmering fluidly with rhythmic accordion movement.

### D. Environment, Physical Geography & Prop Continuity
Warm evening marble hotel lobby gallery (`@LOCATION_REFERENCE`) with soft recessed chandelier bounce light. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking shot framed from waist to heels, 24fps.

### F. Lighting
Warm 3400K evening lobby bounce light skimming deep emerald satin pleat edges.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm waist-to-heel tracking shot as `@PERSON_REFERENCE` strides calmly across polished marble, fanning the crisp emerald pleats of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pivots smoothly to face the warm marble colonnade as the pleated skirt settles into sharp vertical lines.

### H. Audio
Soft rhythmic satin pleat swish, delicate heel taps on marble floor, and quiet evening hotel lobby stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat wrinkled unpleated skirt, neon green glare, extra legs, or distorted heels.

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
