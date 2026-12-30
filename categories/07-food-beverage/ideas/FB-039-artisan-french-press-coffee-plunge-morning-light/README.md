# FB-039: The Copper-Trimmed Glass French Press Morning Plunge

Category: Food and Beverage Commercials
Subcategory: Coffee Brewing & Kitchen
Concept ID: FB-039
Target Audience: Home coffee brewers aged 22–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit oak table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses the brushed-copper knob of a glass French press (`@PRODUCT_REFERENCE`) slowly and steadily downward, separating golden-rich coffee cleanly from the grounds.

## Creative Objective

Show unhurried tactile morning brewing ritual and warm copper-glass craft.

## Why This Concept Works

Slow steady French press plunges in morning window light feel grounding and classic.

## Visual Hook

Fingertips press a brushed-copper plunger steadily downward through rich mahogany coffee grounds in morning sunbeams.

## Required References

- `@PERSON_REFERENCE`: Brewer's hand (`@PERSON_REFERENCE`) wearing a clean charcoal knit cuff.
- `@PRODUCT_REFERENCE`: Architectural borosilicate glass & brushed-copper French press carafe (`@PRODUCT_REFERENCE`) filled with rich dark brewed coffee and golden crema bloom.
- `@LOCATION_REFERENCE`: Sunlit oak kitchen table (`@LOCATION_REFERENCE`) in warm morning rays.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Brewer's hand (`@PERSON_REFERENCE`) wearing a clean charcoal knit cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit oak kitchen table (`@LOCATION_REFERENCE`) in warm morning rays)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural borosilicate glass & brushed-copper French press carafe (`@PRODUCT_REFERENCE`) filled with rich dark brewed coffee and golden crema bloom)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of `@PRODUCT_REFERENCE` topped by rich golden coffee crust as `@PERSON_REFERENCE` rests fingers on the copper knob.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the brushed-copper mesh filter glides smoothly downward, leaving clear dark mahogany brew above.

## Main Production Prompt

### A. Video Objective
Show unhurried tactile morning brewing ritual and warm copper-glass craft.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Brewer's hand (`@PERSON_REFERENCE`) wearing a clean charcoal knit cuff preparing/serving Architectural borosilicate glass & brushed-copper French press carafe (`@PRODUCT_REFERENCE`) filled with rich dark brewed coffee and golden crema bloom.

### D. Environment, Physical Geography & Prop Continuity
Sunlit oak kitchen table (`@LOCATION_REFERENCE`) in warm morning rays. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at carafe height, 24fps.

### F. Lighting
Warm 4600K morning window sunbeams glowing through rich mahogany coffee.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of `@PRODUCT_REFERENCE` topped by rich golden coffee crust as `@PERSON_REFERENCE` rests fingers on the copper knob.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the brushed-copper mesh filter glides smoothly downward, leaving clear dark mahogany brew above.

### H. Audio
Soft delicate stainless-mesh fluid plunge resistance and peaceful morning kitchen stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid violent splashing overflowing coffee, cheap plastic press, garbled glass text, or distorted fingers.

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
