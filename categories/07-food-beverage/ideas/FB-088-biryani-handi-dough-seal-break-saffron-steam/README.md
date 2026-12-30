# FB-088: The Dum Biryani Handi Dough-Seal Break & Saffron Steam

Category: Food and Beverage Commercials
Subcategory: Regional & Heritage Cuisine
Concept ID: FB-088
Target Audience: Foodies and Indian fine-dining audiences aged 18–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a dark carved-wood table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` breaks the baked dough seal and lifts the clay lid off a steaming dum biryani handi (`@PRODUCT_REFERENCE`).

## Creative Objective

Capture dramatic steam bloom, saffron-gold grain separation, and royal aroma.

## Why This Concept Works

The dum handi unsealing is one of Indian cuisine's most iconic reveals.

## Visual Hook

Breaking the baked dough seal lifts fragrant saffron steam—revealing long, fluffy ivory-and-gold basmati grains inside.

## Required References

- `@PERSON_REFERENCE`: Chef's hands (`@PERSON_REFERENCE`) lifting the clay lid off a sealed dum handi.
- `@PRODUCT_REFERENCE`: Earthen clay handi (`@PRODUCT_REFERENCE`) brimming with fluffy long-grain saffron-streaked basmati rice, caramelized onions, and mint.
- `@LOCATION_REFERENCE`: Warm dark carved-wood dining table (`@LOCATION_REFERENCE`) in rich evening light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hands (`@PERSON_REFERENCE`) lifting the clay lid off a sealed dum handi)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm dark carved-wood dining table (`@LOCATION_REFERENCE`) in rich evening light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Earthen clay handi (`@PRODUCT_REFERENCE`) brimming with fluffy long-grain saffron-streaked basmati rice, caramelized onions, and mint)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 50mm close-up of sealed clay handi (`@PRODUCT_REFERENCE`) with golden baked dough rim.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` cracks the dough seal and lifts the lid cleanly, unleashing saffron steam over fluffy basmati.

## Main Production Prompt

### A. Video Objective
Capture dramatic steam bloom, saffron-gold grain separation, and royal aroma.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hands (`@PERSON_REFERENCE`) lifting the clay lid off a sealed dum handi preparing/serving Earthen clay handi (`@PRODUCT_REFERENCE`) brimming with fluffy long-grain saffron-streaked basmati rice, caramelized onions, and mint.

### D. Environment, Physical Geography & Prop Continuity
Warm dark carved-wood dining table (`@LOCATION_REFERENCE`) in rich evening light. Fixed spatial positions throughout.

### E. Cinematography
50mm prime angled slightly above handi rim, 24fps.

### F. Lighting
Warm 3600K evening backlight igniting the sudden vertical cloud of aromatic steam.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 50mm close-up of sealed clay handi (`@PRODUCT_REFERENCE`) with golden baked dough rim.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` cracks the dough seal and lifts the lid cleanly, unleashing saffron steam over fluffy basmati.

### H. Audio
Crisp baked dough crack and soft fragrant steam whoosh. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid mushy clumped sticky rice, burnt black crust, plastic pots, or distorted fingers.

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
