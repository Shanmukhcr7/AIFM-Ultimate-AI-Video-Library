# FB-023: The Poached Egg Golden Yolk Break on Sourdough

Category: Food and Beverage Commercials
Subcategory: Brunch & Café Classics
Concept ID: FB-023
Target Audience: Brunch diners and home-cooking creators aged 18–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit café table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses fork tines gently into a plump poached egg perched atop smashed avocado sourdough (`@PRODUCT_REFERENCE`), releasing a rich golden-orange yolk cascade.

## Creative Objective

Deliver the most reliably satisfying brunch visual hook in 8 seconds.

## Why This Concept Works

Golden poached-egg yolk breaking over bright green avocado on sourdough never fails to engage.

## Visual Hook

Fork tines tap gently into a plump poached egg—sending rich velvety golden-orange yolk cascading over vibrant green smashed avocado.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) holding a brushed stainless fork.
- `@PRODUCT_REFERENCE`: Thick toasted country sourdough slice (`@PRODUCT_REFERENCE`) layered with smashed bright-green avocado, chili flakes, and a plump snow-white poached egg.
- `@LOCATION_REFERENCE`: Sunlit corner café wooden table (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) holding a brushed stainless fork)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit corner café wooden table (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick toasted country sourdough slice (`@PRODUCT_REFERENCE`) layered with smashed bright-green avocado, chili flakes, and a plump snow-white poached egg)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches brushed fork tines gently onto the plump poached egg on `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the delicate egg white parts cleanly, pouring rich velvety golden yolk over vibrant green avocado.

## Main Production Prompt

### A. Video Objective
Deliver the most reliably satisfying brunch visual hook in 8 seconds.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) holding a brushed stainless fork preparing/serving Thick toasted country sourdough slice (`@PRODUCT_REFERENCE`) layered with smashed bright-green avocado, chili flakes, and a plump snow-white poached egg.

### D. Environment, Physical Geography & Prop Continuity
Sunlit corner café wooden table (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at plate height, 24fps.

### F. Lighting
Warm crisp morning café window light (4800K) catching glossy golden-orange egg yolk.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches brushed fork tines gently onto the plump poached egg on `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the delicate egg white parts cleanly, pouring rich velvety golden yolk over vibrant green avocado.

### H. Audio
Soft delicate crisp toast tap and quiet cheerful morning café ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid hard overcooked chalky dry yolk, brown oxidized avocado mush, extra forks, or distorted fingers.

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
