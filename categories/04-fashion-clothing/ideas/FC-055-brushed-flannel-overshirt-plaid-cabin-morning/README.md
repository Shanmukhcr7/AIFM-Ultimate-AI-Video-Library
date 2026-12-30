# FC-055: The Heavyweight Brushed-Cotton Plaid Shirt Cabin

Category: Fashion and Clothing Advertisements
Subcategory: Heritage Casualwear
Concept ID: FC-055
Target Audience: Autumn casualwear and outdoor lifestyle buyers aged 20–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Leaning briefly on a sunlit cabin porch (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls on a plush double-brushed forest-and-ochre flannel shirt (`@PRODUCT_REFERENCE`) and buttons the wrist cuff smoothly.

## Creative Objective

Show velvety 9oz brushed-chamois warmth and crisp bias-cut pocket alignment.

## Why This Concept Works

Thick double-brushed flannel catching autumn light is an evergreen fall wardrobe staple.

## Visual Hook

Macro morning sunlight catches soft double-brushed flannel nap as fingertips button a classic forest-and-ochre tartan cuff.

## Required References

- `@PERSON_REFERENCE`: Man (`@PERSON_REFERENCE`) wearing a clean heavyweight grey crew tee and raw indigo denim.
- `@PRODUCT_REFERENCE`: Plush 9oz double-brushed forest-and-ochre tartan cotton chamois flannel shirt (`@PRODUCT_REFERENCE`) with cat-eye resin buttons and bias-cut pockets.
- `@LOCATION_REFERENCE`: Sunlit timber cabin porch railing (`@LOCATION_REFERENCE`) overlooking crisp autumn pines.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Man (`@PERSON_REFERENCE`) wearing a clean heavyweight grey crew tee and raw indigo denim)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit timber cabin porch railing (`@LOCATION_REFERENCE`) overlooking crisp autumn pines)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Plush 9oz double-brushed forest-and-ochre tartan cotton chamois flannel shirt (`@PRODUCT_REFERENCE`) with cat-eye resin buttons and bias-cut pockets)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot framing the bias-cut tartan chest pocket and soft brushed nap of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` buttons the left wrist cuff cleanly and rolls the sleeve neatly once.

## Main Production Prompt

### A. Video Objective
Show velvety 9oz brushed-chamois warmth and crisp bias-cut pocket alignment.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Man (`@PERSON_REFERENCE`) wearing a clean heavyweight grey crew tee and raw indigo denim wearing/styling Plush 9oz double-brushed forest-and-ochre tartan cotton chamois flannel shirt (`@PRODUCT_REFERENCE`) with cat-eye resin buttons and bias-cut pockets.

### D. Environment, Physical Geography & Prop Continuity
Sunlit timber cabin porch railing (`@LOCATION_REFERENCE`) overlooking crisp autumn pines. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at chest-and-cuff height, 24fps.

### F. Lighting
Warm 4400K crisp autumn morning sunlight grazing plush brushed cotton fibers.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot framing the bias-cut tartan chest pocket and soft brushed nap of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` buttons the left wrist cuff cleanly and rolls the sleeve neatly once.

### H. Audio
Soft plush brushed-cotton fold whisper and quiet crisp autumn morning forest air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wavy distorted plaid grid lines, shiny thin polyester shirt, extra pockets, or distorted fingers.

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
