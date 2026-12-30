# FB-038: The Jewel-Like Ruby Pomegranate Seeds Ceramic Bowl

Category: Food and Beverage Commercials
Subcategory: Fresh Produce & Culinary Prep
Concept ID: FB-038
Target Audience: Home cooks and vibrant-food creators aged 20–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit limestone kitchen island (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours glistening ruby pomegranate arils (`@PRODUCT_REFERENCE`) smoothly from palm into a matte cream stoneware bowl in crisp morning sunbeams.

## Creative Objective

Showcase jewel-like natural produce vibrancy and clean kitchen aesthetics.

## Why This Concept Works

Ruby pomegranate arils falling into cream stoneware look like precious gems in morning light.

## Visual Hook

Hundreds of jewel-like ruby pomegranate arils cascade like glittering gemstones into matte cream stoneware.

## Required References

- `@PERSON_REFERENCE`: Cook's hand (`@PERSON_REFERENCE`) wearing a clean rolled linen cuff.
- `@PRODUCT_REFERENCE`: Glistening jewel-like ruby-crimson pomegranate arils (`@PRODUCT_REFERENCE`) cascading smoothly into a matte cream stoneware prep bowl.
- `@LOCATION_REFERENCE`: Sunlit limestone kitchen island (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Cook's hand (`@PERSON_REFERENCE`) wearing a clean rolled linen cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit limestone kitchen island (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Glistening jewel-like ruby-crimson pomegranate arils (`@PRODUCT_REFERENCE`) cascading smoothly into a matte cream stoneware prep bowl)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of the empty matte cream stoneware bowl resting in warm morning sunbeams.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, glistening ruby pomegranate seeds (`@PRODUCT_REFERENCE`) rain smoothly down into the bowl like crimson jewels.

## Main Production Prompt

### A. Video Objective
Showcase jewel-like natural produce vibrancy and clean kitchen aesthetics.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Cook's hand (`@PERSON_REFERENCE`) wearing a clean rolled linen cuff preparing/serving Glistening jewel-like ruby-crimson pomegranate arils (`@PRODUCT_REFERENCE`) cascading smoothly into a matte cream stoneware prep bowl.

### D. Environment, Physical Geography & Prop Continuity
Sunlit limestone kitchen island (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bowl rim height, 24fps.

### F. Lighting
Warm crisp morning window sunlight (4800K) sparkling through translucent ruby arils.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of the empty matte cream stoneware bowl resting in warm morning sunbeams.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, glistening ruby pomegranate seeds (`@PRODUCT_REFERENCE`) rain smoothly down into the bowl like crimson jewels.

### H. Audio
Crisp rhythmic pitter-patter of fresh arils landing on ceramic and quiet morning stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid messy red juice stains everywhere, bitter white pith chunks, plastic bowls, or distorted fingers.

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
