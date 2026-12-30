# FC-006: The Heavyweight Irish Linen Shirt Sea-Breeze Cuff Roll

Category: Fashion and Clothing Advertisements
Subcategory: Summer Menswear & Natural Fibers
Concept ID: FC-006
Target Audience: Resortwear & minimalist wardrobe buyers aged 24–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing on a sunlit coastal stone balcony (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unbuttons the mother-of-pearl wrist cuff of an ivory linen shirt (`@PRODUCT_REFERENCE`) and rolls the sleeve neatly twice up the forearm.

## Creative Objective

Show breathable slub linen texture and effortless resort-wear polish.

## Why This Concept Works

The two-fold sleeve roll is universally recognizable menswear styling that shows fabric body instantly.

## Visual Hook

Fingertips unbutton a mother-of-pearl cuff and roll crisp heavyweight ivory linen smoothly to the forearm in warm sea breeze.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) with sun-kissed skin wearing tailored sand pleated trousers.
- `@PRODUCT_REFERENCE`: Crisp heavyweight ivory Irish linen long-sleeve button-down shirt (`@PRODUCT_REFERENCE`) with mother-of-pearl buttons and natural slub weave.
- `@LOCATION_REFERENCE`: Sunlit whitewashed coastal stone balcony overlooking calm turquoise sea (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) with sun-kissed skin wearing tailored sand pleated trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit whitewashed coastal stone balcony overlooking calm turquoise sea (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp heavyweight ivory Irish linen long-sleeve button-down shirt (`@PRODUCT_REFERENCE`) with mother-of-pearl buttons and natural slub weave)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm medium shot as `@PERSON_REFERENCE` undoes the mother-of-pearl cuff button on `@PRODUCT_REFERENCE` overlooking turquoise water.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the crisp ivory linen cuff neatly twice up their forearm as soft sea breeze ripples the fabric.

## Main Production Prompt

### A. Video Objective
Show breathable slub linen texture and effortless resort-wear polish.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) with sun-kissed skin wearing tailored sand pleated trousers wearing/styling Crisp heavyweight ivory Irish linen long-sleeve button-down shirt (`@PRODUCT_REFERENCE`) with mother-of-pearl buttons and natural slub weave.

### D. Environment, Physical Geography & Prop Continuity
Sunlit whitewashed coastal stone balcony overlooking calm turquoise sea (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at forearm-to-chest height, 24fps, gentle sea-breeze motion.

### F. Lighting
Bright crisp coastal afternoon sun (5100K) illuminating natural linen weave and sea bokeh.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm medium shot as `@PERSON_REFERENCE` undoes the mother-of-pearl cuff button on `@PRODUCT_REFERENCE` overlooking turquoise water.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the crisp ivory linen cuff neatly twice up their forearm as soft sea breeze ripples the fabric.

### H. Audio
Crisp natural linen fold rustle, subtle mother-of-pearl button click, and calm distant ocean surf. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny synthetic shirt texture, extra buttons, crooked rolled sleeves, or distorted fingers.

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
