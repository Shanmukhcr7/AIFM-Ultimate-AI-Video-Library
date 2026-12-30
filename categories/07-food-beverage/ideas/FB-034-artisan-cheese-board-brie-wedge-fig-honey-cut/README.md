# FB-034: The Triple-Cream Brie Wedge & Fresh Fig Slice

Category: Food and Beverage Commercials
Subcategory: Charcuterie & Entertaining
Concept ID: FB-034
Target Audience: Home hosts and gourmet cheese lovers aged 25–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit garden grazing table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slices a slim brass cheese knife smoothly through a ripened triple-cream Brie wheel (`@PRODUCT_REFERENCE`), tilting the creamy wedge slightly onto dark slate.

## Creative Objective

Show lush room-temperature triple-cream ripeness and effortless hosting beauty.

## Why This Concept Works

Soft oozy Brie wedges paired with fresh ruby figs on dark slate are top Pinterest entertaining saves.

## Visual Hook

A slim brass blade glides effortlessly through bloomy white rind—revealing lush, oozy ivory triple-cream Brie beside fresh ruby figs.

## Required References

- `@PERSON_REFERENCE`: Host's hand (`@PERSON_REFERENCE`) wearing a clean oatmeal linen sleeve holding a slim brass cheese knife.
- `@PRODUCT_REFERENCE`: Ripened bloomy-rind French triple-cream Brie wheel (`@PRODUCT_REFERENCE`) resting on slate beside halved purple-and-ruby fresh figs.
- `@LOCATION_REFERENCE`: Warm sunlit outdoor garden grazing table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hand (`@PERSON_REFERENCE`) wearing a clean oatmeal linen sleeve holding a slim brass cheese knife)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit outdoor garden grazing table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ripened bloomy-rind French triple-cream Brie wheel (`@PRODUCT_REFERENCE`) resting on slate beside halved purple-and-ruby fresh figs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the slim brass blade cleanly downward through `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the creamy wedge eases gently outward revealing lush velvety ivory paste beside halved ruby figs.

## Main Production Prompt

### A. Video Objective
Show lush room-temperature triple-cream ripeness and effortless hosting beauty.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Host's hand (`@PERSON_REFERENCE`) wearing a clean oatmeal linen sleeve holding a slim brass cheese knife preparing/serving Ripened bloomy-rind French triple-cream Brie wheel (`@PRODUCT_REFERENCE`) resting on slate beside halved purple-and-ruby fresh figs.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit outdoor garden grazing table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at slate board height, 24fps.

### F. Lighting
Warm 4400K late-afternoon garden sunlight grazing bloomy rind and ruby fig seeds.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the slim brass blade cleanly downward through `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the creamy wedge eases gently outward revealing lush velvety ivory paste beside halved ruby figs.

### H. Audio
Soft creamy knife slice, subtle slate tap, and peaceful afternoon garden breeze. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid rubbery dry cheddar block, plastic wrap clinging to cheese, garbled wine labels, or distorted fingers.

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
