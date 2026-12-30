# FB-069: The Creamy Burrata Cut Over Sun-Ripened Heirloom Tomatoes

Category: Food and Beverage Commercials
Subcategory: Fresh Salads & Gourmet Dining
Concept ID: FB-069
Target Audience: Foodies and Mediterranean dining lovers aged 22–58
Recommended Platform: Instagram Reels / Pinterest Video (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit limestone garden table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` gently cuts open a fresh burrata (`@PRODUCT_REFERENCE`), spilling lush stracciatella cream over heirloom tomatoes.

## Creative Objective

Highlight delicate mozzarella pouch tension and creamy stracciatella spill.

## Why This Concept Works

Burrata stracciatella spills deliver instant tactile satisfaction.

## Visual Hook

A knife tip parts fresh Pugliese burrata—spilling silky stracciatella cream across jewel-toned heirloom tomatoes and basil oil.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) holding a clean brushed stainless knife and fork.
- `@PRODUCT_REFERENCE`: Fresh Pugliese burrata sphere (`@PRODUCT_REFERENCE`) resting on ruby and gold heirloom tomatoes drizzled with vibrant basil oil.
- `@LOCATION_REFERENCE`: Sun-dappled limestone garden dining table (`@LOCATION_REFERENCE`) in late morning.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) holding a clean brushed stainless knife and fork)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sun-dappled limestone garden dining table (`@LOCATION_REFERENCE`) in late morning)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fresh Pugliese burrata sphere (`@PRODUCT_REFERENCE`) resting on ruby and gold heirloom tomatoes drizzled with vibrant basil oil)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of taut ivory burrata (`@PRODUCT_REFERENCE`) nestled among ruby and gold tomatoes.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slices the top pouch cleanly, spilling rich stracciatella curds and cream.

## Main Production Prompt

### A. Video Objective
Highlight delicate mozzarella pouch tension and creamy stracciatella spill.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) holding a clean brushed stainless knife and fork preparing/serving Fresh Pugliese burrata sphere (`@PRODUCT_REFERENCE`) resting on ruby and gold heirloom tomatoes drizzled with vibrant basil oil.

### D. Environment, Physical Geography & Prop Continuity
Sun-dappled limestone garden dining table (`@LOCATION_REFERENCE`) in late morning. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 30-degree angle, 24fps.

### F. Lighting
Bright warm 4700K garden daylight catching glossy tomato skins and ivory cream.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of taut ivory burrata (`@PRODUCT_REFERENCE`) nestled among ruby and gold tomatoes.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slices the top pouch cleanly, spilling rich stracciatella curds and cream.

### H. Audio
Soft delicate cutlery tap and quiet summer garden breeze. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid rubbery dry cheese blocks, wilted brown lettuce, plastic forks, or distorted fingers.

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
