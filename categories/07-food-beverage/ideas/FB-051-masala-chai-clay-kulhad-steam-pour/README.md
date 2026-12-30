# FB-051: The Street-Side Masala Chai Clay Kulhad High Pour

Category: Food and Beverage Commercials
Subcategory: Spiced Tea & Regional Beverages
Concept ID: FB-051
Target Audience: Tea lovers and beverage brands aged 18–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit brass tea stall (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pours bubbling spiced masala chai from height into a terracotta kulhad (`@PRODUCT_REFERENCE`), raising fragrant steam.

## Creative Objective

Celebrate authentic street-chai aroma, warm terracotta texture, and dramatic high pour.

## Why This Concept Works

High-arc chai pours paired with clay kulhad steam deliver unmistakable cultural warmth.

## Visual Hook

Steaming caramel masala chai arcs cleanly from a brass kettle into an earthy terracotta kulhad—sending spiced steam curling upward.

## Required References

- `@PERSON_REFERENCE`: Chai maker's hands (`@PERSON_REFERENCE`) wearing a rolled cotton kurta sleeve.
- `@PRODUCT_REFERENCE`: Unbaked terracotta clay kulhad cup (`@PRODUCT_REFERENCE`) catching a high golden-caramel stream of spiced masala chai topped with crushed green cardamom.
- `@LOCATION_REFERENCE`: Warm brass-kettle tea stall counter (`@LOCATION_REFERENCE`) in crisp early-morning golden light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chai maker's hands (`@PERSON_REFERENCE`) wearing a rolled cotton kurta sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm brass-kettle tea stall counter (`@LOCATION_REFERENCE`) in crisp early-morning golden light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Unbaked terracotta clay kulhad cup (`@PRODUCT_REFERENCE`) catching a high golden-caramel stream of spiced masala chai topped with crushed green cardamom)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of empty terracotta kulhad (`@PRODUCT_REFERENCE`) resting on weathered wood as steam begins.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours a steady caramel chai ribbon from brass spout into `@PRODUCT_REFERENCE`, creating creamy froth.

## Main Production Prompt

### A. Video Objective
Celebrate authentic street-chai aroma, warm terracotta texture, and dramatic high pour.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Chai maker's hands (`@PERSON_REFERENCE`) wearing a rolled cotton kurta sleeve preparing/serving Unbaked terracotta clay kulhad cup (`@PRODUCT_REFERENCE`) catching a high golden-caramel stream of spiced masala chai topped with crushed green cardamom.

### D. Environment, Physical Geography & Prop Continuity
Warm brass-kettle tea stall counter (`@LOCATION_REFERENCE`) in crisp early-morning golden light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at kulhad rim level, 24fps.

### F. Lighting
Warm 4200K morning side-backlight catching rising steam and golden tea foam.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of empty terracotta kulhad (`@PRODUCT_REFERENCE`) resting on weathered wood as steam begins.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pours a steady caramel chai ribbon from brass spout into `@PRODUCT_REFERENCE`, creating creamy froth.

### H. Audio
Bubbling chai pour splash into porous terracotta clay and quiet morning street breeze. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid plastic cups, spilled tea puddles overflowing wildly, extra hands, or distorted fingers.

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
