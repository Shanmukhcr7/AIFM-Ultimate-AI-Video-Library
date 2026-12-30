# FB-091: The Baja Crispy Taco Chipotle Crema Zigzag

Category: Food and Beverage Commercials
Subcategory: Fresh Dips & Latin Craft
Concept ID: FB-091
Target Audience: Street food and coastal dining fans aged 18–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit coastal teak bar (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` finishes a crisp Baja fish taco (`@PRODUCT_REFERENCE`) with a clean zigzag of chipotle-lime crema.

## Creative Objective

Show vibrant coastal color contrast and crisp batter texture.

## Why This Concept Works

Clean sauce zigzags over crisp colorful tacos always pop on vertical feeds.

## Visual Hook

Velvety chipotle-lime crema zigzags cleanly across crisp golden Baja fish and bright ruby cabbage slaw.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) drizzling crema cleanly from a fine-tip squeeze bottle.
- `@PRODUCT_REFERENCE`: Warm corn tortilla taco (`@PRODUCT_REFERENCE`) filled with crisp golden battered fish, ruby cabbage slaw, avocado, and chipotle lime crema.
- `@LOCATION_REFERENCE`: Sunlit weathered teak coastal taco bar (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) drizzling crema cleanly from a fine-tip squeeze bottle)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit weathered teak coastal taco bar (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Warm corn tortilla taco (`@PRODUCT_REFERENCE`) filled with crisp golden battered fish, ruby cabbage slaw, avocado, and chipotle lime crema)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crisp golden Baja taco (`@PRODUCT_REFERENCE`) loaded with fresh ruby slaw.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a clean glossy ribbon of chipotle crema across the top.

## Main Production Prompt

### A. Video Objective
Show vibrant coastal color contrast and crisp batter texture.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) drizzling crema cleanly from a fine-tip squeeze bottle preparing/serving Warm corn tortilla taco (`@PRODUCT_REFERENCE`) filled with crisp golden battered fish, ruby cabbage slaw, avocado, and chipotle lime crema.

### D. Environment, Physical Geography & Prop Continuity
Sunlit weathered teak coastal taco bar (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at taco eye-level, 24fps.

### F. Lighting
Bright warm 4800K coastal afternoon sun illuminating crisp batter and ruby slaw.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crisp golden Baja taco (`@PRODUCT_REFERENCE`) loaded with fresh ruby slaw.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps a clean glossy ribbon of chipotle crema across the top.

### H. Audio
Subtle coastal breeze and quiet taco stand ambiance. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid soggy torn tortilla, greasy limp fish, messy sloppy puddle, or distorted fingers.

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
