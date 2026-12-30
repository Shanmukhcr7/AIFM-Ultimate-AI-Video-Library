# FB-058: The Emerald Cold-Pressed Olive Oil & Flaky Sea Salt Pour

Category: Food and Beverage Commercials
Subcategory: Pantry & Gourmet Oils
Concept ID: FB-058
Target Audience: Home cooks and gourmet grocery shoppers aged 24–60
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit travertine table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours luminous emerald-gold extra virgin olive oil (`@PRODUCT_REFERENCE`) over flaky sea salt and fresh rosemary.

## Creative Objective

Highlight rich cold-pressed color, viscous ribbon pour, and Mediterranean purity.

## Why This Concept Works

Backlit emerald oil ribbons convey artisanal quality in seconds.

## Visual Hook

Luminous emerald-gold olive oil ribbons smoothly into handmade stoneware—catching flaky Maldon salt crystals in warm sun.

## Required References

- `@PERSON_REFERENCE`: Host's hand (`@PERSON_REFERENCE`) pouring from a dark green glass bottle.
- `@PRODUCT_REFERENCE`: Luminous emerald-gold cold-pressed extra virgin olive oil (`@PRODUCT_REFERENCE`) pooling into a shallow handmade ceramic dish with flaky sea salt and rosemary.
- `@LOCATION_REFERENCE`: Sun-drenched travertine Mediterranean kitchen table (`@LOCATION_REFERENCE`) in late afternoon.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hand (`@PERSON_REFERENCE`) pouring from a dark green glass bottle)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sun-drenched travertine Mediterranean kitchen table (`@LOCATION_REFERENCE`) in late afternoon)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Luminous emerald-gold cold-pressed extra virgin olive oil (`@PRODUCT_REFERENCE`) pooling into a shallow handmade ceramic dish with flaky sea salt and rosemary)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of handmade ceramic dish holding crisp pyramid sea salt flakes and rosemary sprig.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours a glossy emerald-gold stream of `@PRODUCT_REFERENCE` swirling around the salt crystals.

## Main Production Prompt

### A. Video Objective
Highlight rich cold-pressed color, viscous ribbon pour, and Mediterranean purity.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Host's hand (`@PERSON_REFERENCE`) pouring from a dark green glass bottle preparing/serving Luminous emerald-gold cold-pressed extra virgin olive oil (`@PRODUCT_REFERENCE`) pooling into a shallow handmade ceramic dish with flaky sea salt and rosemary.

### D. Environment, Physical Geography & Prop Continuity
Sun-drenched travertine Mediterranean kitchen table (`@LOCATION_REFERENCE`) in late afternoon. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at rim height, 24fps.

### F. Lighting
Warm 4200K late-afternoon sunlight refracting brilliantly through emerald oil stream.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of handmade ceramic dish holding crisp pyramid sea salt flakes and rosemary sprig.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours a glossy emerald-gold stream of `@PRODUCT_REFERENCE` swirling around the salt crystals.

### H. Audio
Soft viscous oil pour ribbon and quiet sunlit kitchen stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid watery pale yellow cooking oil, plastic squeeze bottles, garbled labels, or distorted fingers.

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

- **Formula:** `[CHARACTER/DISH SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking appetizing food texture, crust/liquid viscosity, and tableware geometry before video generation prevents morphing artifacts.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth tabletop slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the food/character and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal menu variations for instant visual consistency.
- Add menu typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form culinary ASMR & specialty food commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
