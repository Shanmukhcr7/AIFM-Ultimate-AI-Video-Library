# SE-029: The Minimalist Smart Audio Glasses Street-Walk Reflection

Category: Smartphone and Electronics Advertisements
Subcategory: Wearable Tech
Concept ID: SE-029
Target Audience: Urban professionals, commuters, and design-forward tech buyers aged 24–45
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking down a sunlit stone café street (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wears slim matte-tortoiseshell smart audio glasses (`@PRODUCT_REFERENCE`), tapping the slim temple lightly once with a natural smile.

## Creative Objective

Prove smart audio eyewear looks like timeless everyday eyewear rather than bulky tech.

## Why This Concept Works

Wearable glasses fail if they look robotic; classic tortoiseshell styling in morning street light sells instant social acceptability.

## Visual Hook

Close-up of clean tortoiseshell eyewear catching morning sun—indistinguishable from classic optical frames until a gentle finger tap activates the temple.

## Required References

- `@PERSON_REFERENCE`: Young creative director (`@PERSON_REFERENCE`) wearing a tailored camel trench coat over a crisp white tee.
- `@PRODUCT_REFERENCE`: Sleek matte-tortoiseshell acetate smart audio glasses (`@PRODUCT_REFERENCE`) with ultra-slim discreet micro-speaker temples and clear optical lenses.
- `@LOCATION_REFERENCE`: Sunlit European-style stone café street (`@LOCATION_REFERENCE`) with soft morning shadows and warm architectural facades.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Young creative director (`@PERSON_REFERENCE`) wearing a tailored camel trench coat over a crisp white tee)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit European-style stone café street (`@LOCATION_REFERENCE`) with soft morning shadows and warm architectural facades)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-tortoiseshell acetate smart audio glasses (`@PRODUCT_REFERENCE`) with ultra-slim discreet micro-speaker temples and clear optical lenses)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm gimbal walk-back as `@PERSON_REFERENCE` strolls calmly along the sunlit street wearing `@PRODUCT_REFERENCE`, clear lenses catching natural sky.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` raises two fingers briefly to tap the slim right temple of `@PRODUCT_REFERENCE` gently and continues walking with a relaxed expression.

## Main Production Prompt

### A. Video Objective
Prove smart audio eyewear looks like timeless everyday eyewear rather than bulky tech.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Young creative director (`@PERSON_REFERENCE`) wearing a tailored camel trench coat over a crisp white tee interacting naturally with Sleek matte-tortoiseshell acetate smart audio glasses (`@PRODUCT_REFERENCE`) with ultra-slim discreet micro-speaker temples and clear optical lenses.

### D. Environment, Physical Geography & Prop Continuity
Sunlit European-style stone café street (`@LOCATION_REFERENCE`) with soft morning shadows and warm architectural facades. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking medium close-up at 24fps, smooth backward walk.

### F. Lighting
Warm crisp morning sunlight (4700K) with soft street bounce fill and clean lens anti-reflective clarity.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm gimbal walk-back as `@PERSON_REFERENCE` strolls calmly along the sunlit street wearing `@PRODUCT_REFERENCE`, clear lenses catching natural sky.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` raises two fingers briefly to tap the slim right temple of `@PRODUCT_REFERENCE` gently and continues walking with a relaxed expression.

### H. Audio
Soft footsteps on stone pavement, gentle morning street breeze, and subtle crisp temple touch click. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid chunky glowing LED bars on frames, shifting frame color, distorted eyes behind lenses, or extra fingers.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
