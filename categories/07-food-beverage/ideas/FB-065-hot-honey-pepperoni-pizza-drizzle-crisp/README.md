# FB-065: The Crispy Cup-and-Char Pepperoni Hot Honey Drizzle

Category: Food and Beverage Commercials
Subcategory: Artisan Pizzeria & Dining
Concept ID: FB-065
Target Audience: Foodies and pizzeria customers aged 16–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a dark oak pizzeria table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` drizzles translucent chili-infused hot honey across crispy cup-and-char pepperoni pizza (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase the sweet-heat glossy contrast on crispy pepperoni cups.

## Why This Concept Works

Hot honey over cup-and-char pepperoni is a proven modern pizza craze.

## Visual Hook

Chili-infused amber hot honey zigzags slowly across cupped, crispy-edged pepperoni—catching glistening light in every curl.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) gently tilting a small wooden honey dipper.
- `@PRODUCT_REFERENCE`: Crisp artisan pizza (`@PRODUCT_REFERENCE`) covered in cupped, charred-edge pepperoni cups, melted mozzarella, and chili-infused amber hot honey.
- `@LOCATION_REFERENCE`: Dark charred oak pizzeria table (`@LOCATION_REFERENCE`) in warm evening light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) gently tilting a small wooden honey dipper)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark charred oak pizzeria table (`@LOCATION_REFERENCE`) in warm evening light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp artisan pizza (`@PRODUCT_REFERENCE`) covered in cupped, charred-edge pepperoni cups, melted mozzarella, and chili-infused amber hot honey)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crisp cupped pepperoni slices shimmering slightly with warm oil.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a golden ribbon of chili hot honey cleanly across `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Showcase the sweet-heat glossy contrast on crispy pepperoni cups.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) gently tilting a small wooden honey dipper preparing/serving Crisp artisan pizza (`@PRODUCT_REFERENCE`) covered in cupped, charred-edge pepperoni cups, melted mozzarella, and chili-infused amber hot honey.

### D. Environment, Physical Geography & Prop Continuity
Dark charred oak pizzeria table (`@LOCATION_REFERENCE`) in warm evening light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 35-degree overhead tilt, 24fps.

### F. Lighting
Warm 3500K evening trattoria light glinting off amber honey threads and crisp pepperoni rims.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crisp cupped pepperoni slices shimmering slightly with warm oil.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a golden ribbon of chili hot honey cleanly across `@PRODUCT_REFERENCE`.

### H. Audio
Subtle warm kitchen hum and crisp crust ambience. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soggy limp deli meat, watery syrup flood, garbled boxes, or distorted fingers.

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
