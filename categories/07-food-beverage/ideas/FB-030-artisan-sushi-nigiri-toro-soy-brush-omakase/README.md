# FB-030: The Omakase Chutoro Nigiri Nikiri Soy Brush

Category: Food and Beverage Commercials
Subcategory: Omakase & Fine Japanese
Concept ID: FB-030
Target Audience: Sushi connoisseurs and fine-dining patrons aged 24–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a serene hinoki omakase counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` paints one delicate, glistening glaze stroke of aged nikiri soy smoothly across a piece of marbled chutoro nigiri (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase knife-cut fish marbling and restrained omakase reverence.

## Why This Concept Works

One silent bamboo-brush nikiri soy glaze on marbled chutoro is pure fine-dining meditation.

## Visual Hook

Extreme macro of a fine bamboo brush painting one glistening glaze stroke of aged nikiri soy across marbled blush chutoro.

## Required References

- `@PERSON_REFERENCE`: Itamae sushi chef's hand (`@PERSON_REFERENCE`) wearing a crisp white chef sleeve holding a fine bamboo nikiri brush.
- `@PRODUCT_REFERENCE`: Sculpted blush-pink marbled chutoro tuna nigiri (`@PRODUCT_REFERENCE`) resting neatly on pale hinoki wood receiving one delicate glaze stroke of aged nikiri soy.
- `@LOCATION_REFERENCE`: Minimalist sunlit Kyoto-style hinoki-wood omakase counter (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Itamae sushi chef's hand (`@PERSON_REFERENCE`) wearing a crisp white chef sleeve holding a fine bamboo nikiri brush)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit Kyoto-style hinoki-wood omakase counter (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted blush-pink marbled chutoro tuna nigiri (`@PRODUCT_REFERENCE`) resting neatly on pale hinoki wood receiving one delicate glaze stroke of aged nikiri soy)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up framing the delicate blush marbled chutoro nigiri (`@PRODUCT_REFERENCE`) resting on hinoki wood.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps the fine bamboo brush cleanly across the fish, leaving a mirror-gloss amber glaze.

## Main Production Prompt

### A. Video Objective
Showcase knife-cut fish marbling and restrained omakase reverence.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Itamae sushi chef's hand (`@PERSON_REFERENCE`) wearing a crisp white chef sleeve holding a fine bamboo nikiri brush preparing/serving Sculpted blush-pink marbled chutoro tuna nigiri (`@PRODUCT_REFERENCE`) resting neatly on pale hinoki wood receiving one delicate glaze stroke of aged nikiri soy.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit Kyoto-style hinoki-wood omakase counter (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on the nigiri piece, 24fps.

### F. Lighting
Soft warm hinoki-counter light (4800K) catching glossy nikiri glaze and fine fish marbling.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up framing the delicate blush marbled chutoro nigiri (`@PRODUCT_REFERENCE`) resting on hinoki wood.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps the fine bamboo brush cleanly across the fish, leaving a mirror-gloss amber glaze.

### H. Audio
Serene quiet omakase counter stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant messy soy sauce puddle flooding rice, cheap plastic bento tray, extra hands, or distorted fingers.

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
