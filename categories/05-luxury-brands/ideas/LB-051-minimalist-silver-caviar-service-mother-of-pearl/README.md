# LB-051: The Mother-of-Pearl Spoon & Chilled Crystal Bowl

Category: Luxury Brand Commercials
Subcategory: Haute Gastronomy & Tableware
Concept ID: LB-051
Target Audience: Fine dining hosts and luxury hospitality connoisseurs aged 30–65
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a candlelit white-linen table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts an iridescent mother-of-pearl tasting spoon (`@PRODUCT_REFERENCE`) smoothly beside a chilled crystal crushed-ice bowl catching warm evening reflection.

## Creative Objective

Showcase non-reactive mother-of-pearl craft and white-glove culinary theater.

## Why This Concept Works

Mother-of-pearl spoons catching warm candlelight over crushed ice define classic fine-dining ritual.

## Visual Hook

White-gloved fingertips lift a hand-carved iridescent mother-of-pearl spoon gently above sparkling crushed crystal ice.

## Required References

- `@PERSON_REFERENCE`: Server's white-gloved hand (`@PERSON_REFERENCE`) wearing crisp white cotton service gloves.
- `@PRODUCT_REFERENCE`: Hand-carved iridescent white mother-of-pearl tasting spoon (`@PRODUCT_REFERENCE`) resting beside a hand-blown crystal crushed-ice server.
- `@LOCATION_REFERENCE`: Quiet candlelit Michelin-style linen dining table (`@LOCATION_REFERENCE`) in soft evening glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Server's white-gloved hand (`@PERSON_REFERENCE`) wearing crisp white cotton service gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet candlelit Michelin-style linen dining table (`@LOCATION_REFERENCE`) in soft evening glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-carved iridescent white mother-of-pearl tasting spoon (`@PRODUCT_REFERENCE`) resting beside a hand-blown crystal crushed-ice server)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of sparkling crushed ice inside the crystal server beside `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` gently in warm candlelight and places it cleanly onto a porcelain rest.

## Main Production Prompt

### A. Video Objective
Showcase non-reactive mother-of-pearl craft and white-glove culinary theater.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Server's white-gloved hand (`@PERSON_REFERENCE`) wearing crisp white cotton service gloves interacting gracefully with Hand-carved iridescent white mother-of-pearl tasting spoon (`@PRODUCT_REFERENCE`) resting beside a hand-blown crystal crushed-ice server.

### D. Environment, Physical Geography & Prop Continuity
Quiet candlelit Michelin-style linen dining table (`@LOCATION_REFERENCE`) in soft evening glow. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at table height, 24fps, crisp nacre luster focus.

### F. Lighting
Warm 2800K intimate dining candlelight sparkling across crushed ice and iridescent pearl.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of sparkling crushed ice inside the crystal server beside `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` gently in warm candlelight and places it cleanly onto a porcelain rest.

### H. Audio
Crisp subtle crushed-ice settle, soft porcelain tap, and serene quiet dining-salon stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap plastic spoons, garbled menu cards, messy spills, or distorted gloves.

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
