# FB-074: The Aburi Salmon Nigiri Flame Sear & Nikiri Brush

Category: Food and Beverage Commercials
Subcategory: Sushi & Japanese Craft
Concept ID: FB-074
Target Audience: Fine dining and sushi enthusiasts aged 22–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a hinoki cypress omakase counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lightly flame-sears marbled salmon belly nigiri (`@PRODUCT_REFERENCE`) and finishes with a delicate nikiri soy brush.

## Creative Objective

Show precision flame-kissed caramelization and delicate omakase craft.

## Why This Concept Works

Aburi salmon torch sear + glistening fat bubbles is a premier Japanese dining hook.

## Visual Hook

A clean blue torch flame kisses marbled salmon belly—blistering fat droplets into a glossy caramelized glaze.

## Required References

- `@PERSON_REFERENCE`: Itamae chef's hand (`@PERSON_REFERENCE`) holding a culinary torch then a delicate soy brush.
- `@PRODUCT_REFERENCE`: Marbled coral Atlantic salmon belly nigiri (`@PRODUCT_REFERENCE`) over seasoned shari rice on dark slate.
- `@LOCATION_REFERENCE`: Clean hinoki cypress omakase sushi counter (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Itamae chef's hand (`@PERSON_REFERENCE`) holding a culinary torch then a delicate soy brush)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean hinoki cypress omakase sushi counter (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Marbled coral Atlantic salmon belly nigiri (`@PRODUCT_REFERENCE`) over seasoned shari rice on dark slate)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as blue torch flame sweeps gently over marbled salmon nigiri (`@PRODUCT_REFERENCE`), bubbling natural oils.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a delicate glossy stroke of nikiri soy across the seared fish.

## Main Production Prompt

### A. Video Objective
Show precision flame-kissed caramelization and delicate omakase craft.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Itamae chef's hand (`@PERSON_REFERENCE`) holding a culinary torch then a delicate soy brush preparing/serving Marbled coral Atlantic salmon belly nigiri (`@PRODUCT_REFERENCE`) over seasoned shari rice on dark slate.

### D. Environment, Physical Geography & Prop Continuity
Clean hinoki cypress omakase sushi counter (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at hinoki counter level, 24fps.

### F. Lighting
Warm 3800K spotlight over hinoki wood catching sizzling fat sheen.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as blue torch flame sweeps gently over marbled salmon nigiri (`@PRODUCT_REFERENCE`), bubbling natural oils.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a delicate glossy stroke of nikiri soy across the seared fish.

### H. Audio
Gentle torch whoosh, delicate oil crackle, and serene omakase quiet. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid burnt black fish, falling apart rice mush, plastic grass dividers, or distorted fingers.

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
- **Duration:** 10 seconds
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
