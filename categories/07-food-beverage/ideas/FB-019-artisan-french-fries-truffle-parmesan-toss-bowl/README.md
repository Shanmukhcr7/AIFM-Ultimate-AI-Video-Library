# FB-019: The Double-Fried Shoestring Fries Sea-Salt Toss

Category: Food and Beverage Commercials
Subcategory: Savory Comfort & Bistro
Concept ID: FB-019
Target Audience: Bistro diners and comfort-food fans aged 18–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit bistro prep pass (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tosses golden double-fried shoestring frites (`@PRODUCT_REFERENCE`) smoothly upward in a stainless bowl, scattering flaky sea salt and fresh green parsley evenly.

## Creative Objective

Showcase crisp dry exterior crunch without greasy sogginess.

## Why This Concept Works

Audible dry fry-rattle tossing in a stainless bowl proves crispness faster than any bite.

## Visual Hook

Listen to that crisp dry audible rattle as golden double-fried shoestring frites tumble cleanly with flaky sea salt.

## Required References

- `@PERSON_REFERENCE`: Chef's hands (`@PERSON_REFERENCE`) gripping a brushed stainless-steel tossing bowl.
- `@PRODUCT_REFERENCE`: Crisp golden-brown double-fried shoestring frites (`@PRODUCT_REFERENCE`) tossed lightly with flaky Maldon sea salt and finely chopped fresh parsley.
- `@LOCATION_REFERENCE`: Warm sunlit French bistro stainless prep pass (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hands (`@PERSON_REFERENCE`) gripping a brushed stainless-steel tossing bowl)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit French bistro stainless prep pass (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp golden-brown double-fried shoestring frites (`@PRODUCT_REFERENCE`) tossed lightly with flaky Maldon sea salt and finely chopped fresh parsley)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` sprinkles flaky sea salt and chopped parsley over `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flips the stainless bowl briskly, tossing golden frites smoothly upward in crisp motion.

## Main Production Prompt

### A. Video Objective
Showcase crisp dry exterior crunch without greasy sogginess.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chef's hands (`@PERSON_REFERENCE`) gripping a brushed stainless-steel tossing bowl preparing/serving Crisp golden-brown double-fried shoestring frites (`@PRODUCT_REFERENCE`) tossed lightly with flaky Maldon sea salt and finely chopped fresh parsley.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit French bistro stainless prep pass (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at bowl-rim height, 24fps.

### F. Lighting
Warm crisp kitchen window light (4800K) catching golden crisp potato edges and falling salt flakes.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` sprinkles flaky sea salt and chopped parsley over `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flips the stainless bowl briskly, tossing golden frites smoothly upward in crisp motion.

### H. Audio
Crisp unmistakable dry golden potato rattle-crunch inside stainless steel and quiet kitchen tone. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid limp pale soggy wet fries, dripping oil puddles, garbled bowl logos, or distorted fingers.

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
