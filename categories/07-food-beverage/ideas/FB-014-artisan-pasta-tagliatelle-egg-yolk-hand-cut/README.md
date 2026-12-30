# FB-014: The Fresh Egg-Yolk Tagliatelle Nest Flour Toss

Category: Food and Beverage Commercials
Subcategory: Artisan Pasta & Italian Craft
Concept ID: FB-014
Target Audience: Home cooks, pasta lovers, and culinary students aged 20–58
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit wooden pasta table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides fingers gently beneath freshly cut golden egg-yolk tagliatelle (`@PRODUCT_REFERENCE`) and lifts the silky ribbons cleanly into morning sunbeams.

## Creative Objective

Celebrate rich golden egg-yolk pasta color and delicate handmade texture.

## Why This Concept Works

Golden pasta ribbons cascading off flour-dusted hands in sunbeams is timeless culinary cinema.

## Visual Hook

Flour-dusted hands lift golden hand-cut egg tagliatelle ribbons cleanly upward—shaking off fine semolina dust in warm sunbeams.

## Required References

- `@PERSON_REFERENCE`: Pasta maker's hands (`@PERSON_REFERENCE`) dusted lightly with fine semolina flour.
- `@PRODUCT_REFERENCE`: Silky golden egg-yolk hand-cut fresh tagliatelle pasta ribbons (`@PRODUCT_REFERENCE`) lifted gently from a wooden pasta board in a dusting of semolina.
- `@LOCATION_REFERENCE`: Sunlit rustic wooden Italian kitchen pasta table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pasta maker's hands (`@PERSON_REFERENCE`) dusted lightly with fine semolina flour)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit rustic wooden Italian kitchen pasta table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Silky golden egg-yolk hand-cut fresh tagliatelle pasta ribbons (`@PRODUCT_REFERENCE`) lifted gently from a wooden pasta board in a dusting of semolina)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` gathers freshly cut golden ribbons of `@PRODUCT_REFERENCE` gently off the wooden board.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the silky golden pasta strands upward, letting fine semolina dust drift softly in sunbeams.

## Main Production Prompt

### A. Video Objective
Celebrate rich golden egg-yolk pasta color and delicate handmade texture.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Pasta maker's hands (`@PERSON_REFERENCE`) dusted lightly with fine semolina flour preparing/serving Silky golden egg-yolk hand-cut fresh tagliatelle pasta ribbons (`@PRODUCT_REFERENCE`) lifted gently from a wooden pasta board in a dusting of semolina.

### D. Environment, Physical Geography & Prop Continuity
Sunlit rustic wooden Italian kitchen pasta table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at board height, 24fps.

### F. Lighting
Warm 4500K morning kitchen window sunbeams backlighting floating semolina flour dust.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` gathers freshly cut golden ribbons of `@PRODUCT_REFERENCE` gently off the wooden board.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the silky golden pasta strands upward, letting fine semolina dust drift softly in sunbeams.

### H. Audio
Soft dry semolina flour brush, gentle silky pasta ribbon rustle, and quiet morning kitchen stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid boiled mushy pasta globs, plastic store packaging, extra fingers, or messy sauce splatters.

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
