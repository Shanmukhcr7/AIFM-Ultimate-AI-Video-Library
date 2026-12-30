# LB-032: The Single-Estate Stoneware Olive Oil Harvest Pour

Category: Luxury Brand Commercials
Subcategory: Gourmet Estate & Culinary Luxury
Concept ID: LB-032
Target Audience: Culinary connoisseurs and luxury pantry buyers aged 26–60
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit Tuscan limestone table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tilts a matte stoneware estate bottle (`@PRODUCT_REFERENCE`) smoothly, drizzling luminous emerald-gold olive oil cleanly onto torn crusty sourdough.

## Creative Objective

Sell cold-pressed culinary purity and heirloom ceramic pantry design.

## Why This Concept Works

Luminous emerald-gold oil catching afternoon sun on warm crusty bread triggers immediate sensory cravings.

## Visual Hook

Vibrant emerald-gold first-press extra-virgin olive oil ribbons slowly from a matte Tuscan stoneware bottle onto warm crusty sourdough.

## Required References

- `@PERSON_REFERENCE`: Chef's hand (`@PERSON_REFERENCE`) wearing a clean rolled ecru linen sleeve.
- `@PRODUCT_REFERENCE`: Matte-cream glazed Tuscan stoneware estate olive oil bottle (`@PRODUCT_REFERENCE`) with natural cork-and-brass pour spout.
- `@LOCATION_REFERENCE`: Sunlit weathered limestone outdoor farmhouse kitchen table (`@LOCATION_REFERENCE`) beside crusty sourdough bread in a ceramic dish.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chef's hand (`@PERSON_REFERENCE`) wearing a clean rolled ecru linen sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit weathered limestone outdoor farmhouse kitchen table (`@LOCATION_REFERENCE`) beside crusty sourdough bread in a ceramic dish)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-cream glazed Tuscan stoneware estate olive oil bottle (`@PRODUCT_REFERENCE`) with natural cork-and-brass pour spout)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` tilts `@PRODUCT_REFERENCE` cleanly over torn crusty sourdough in a ceramic dish.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a thick luminous ribbon of emerald-gold oil pools gently into sourdough crevices as the bottle lifts cleanly.

## Main Production Prompt

### A. Video Objective
Sell cold-pressed culinary purity and heirloom ceramic pantry design.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Chef's hand (`@PERSON_REFERENCE`) wearing a clean rolled ecru linen sleeve interacting gracefully with Matte-cream glazed Tuscan stoneware estate olive oil bottle (`@PRODUCT_REFERENCE`) with natural cork-and-brass pour spout.

### D. Environment, Physical Geography & Prop Continuity
Sunlit weathered limestone outdoor farmhouse kitchen table (`@LOCATION_REFERENCE`) beside crusty sourdough bread in a ceramic dish. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at dish height, 24fps, crisp liquid viscosity focus.

### F. Lighting
Warm 4300K late-afternoon Italian sun backlighting translucent emerald-gold olive oil.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` tilts `@PRODUCT_REFERENCE` cleanly over torn crusty sourdough in a ceramic dish.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a thick luminous ribbon of emerald-gold oil pools gently into sourdough crevices as the bottle lifts cleanly.

### H. Audio
Soft velvety oil drizzle, gentle olive-grove afternoon breeze, and peaceful farmhouse stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled bottle label text, cloudy murky oil, plastic screw caps, or distorted fingers.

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

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
