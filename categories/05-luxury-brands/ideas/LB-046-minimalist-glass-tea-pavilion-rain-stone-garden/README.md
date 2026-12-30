# LB-046: The Minimalist Glass Tea Pavilion Monsoon Rain

Category: Luxury Brand Commercials
Subcategory: Architectural Sanctuary & Hospitality
Concept ID: LB-046
Target Audience: Luxury resort guests, architects, and mindfulness patrons aged 26–65
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Surrounded by rain-washed mossy garden stones (`@LOCATION_REFERENCE`), a cantilevered blackened-steel glass tea pavilion (`@PRODUCT_REFERENCE`) glows warmly from within as gentle rain beads down frameless glass.

## Creative Objective

Sell tranquil luxury resort architecture uniting shelter and wild nature.

## Why This Concept Works

Rain-streaked frameless glass overlooking mossy stone while a kettle steams inside creates instant calm.

## Visual Hook

Raindrops cascade peacefully down frameless glass walls while warm cast-iron kettle steam rises inside a quiet cedar-and-tatami pavilion.

## Required References

- `@PRODUCT_REFERENCE`: Cantilevered blackened-steel & floor-to-ceiling frameless glass private tea pavilion (`@PRODUCT_REFERENCE`) with warm tatami seating and steaming cast-iron tetsubin kettle.
- `@LOCATION_REFERENCE`: Lush mossy Japanese-inspired stone courtyard garden during steady gentle rain (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Lush mossy Japanese-inspired stone courtyard garden during steady gentle rain (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cantilevered blackened-steel & floor-to-ceiling frameless glass private tea pavilion (`@PRODUCT_REFERENCE`) with warm tatami seating and steaming cast-iron tetsubin kettle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 35mm architectural push-in across wet mossy stones toward the warm glowing frameless glass of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle rain beads trail down the glass pane framing the warm tatami interior and softly steaming kettle.

## Main Production Prompt

### A. Video Objective
Sell tranquil luxury resort architecture uniting shelter and wild nature.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Cantilevered blackened-steel & floor-to-ceiling frameless glass private tea pavilion (`@PRODUCT_REFERENCE`) with warm tatami seating and steaming cast-iron tetsubin kettle.

### D. Environment, Physical Geography & Prop Continuity
Lush mossy Japanese-inspired stone courtyard garden during steady gentle rain (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
35mm architectural tripod shot pushing gently closer to the glowing glass corner, 24fps.

### F. Lighting
Cool rainy afternoon moss daylight (6000K) contrasting against cozy 2800K warm pavilion interior.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 35mm architectural push-in across wet mossy stones toward the warm glowing frameless glass of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle rain beads trail down the glass pane framing the warm tatami interior and softly steaming kettle.

### H. Audio
Soothing steady rain patter on stone and roof overhang with serene distant garden stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh neon spa signs, garbled wood plaques, crooked steel beams, or crowded tourists.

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
