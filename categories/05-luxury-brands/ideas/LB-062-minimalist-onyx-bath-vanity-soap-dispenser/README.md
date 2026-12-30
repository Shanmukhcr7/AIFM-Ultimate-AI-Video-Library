# LB-062: The Carved Honey-Onyx & Brass Architectural Basin

Category: Luxury Brand Commercials
Subcategory: Luxury Bath & Stonecraft
Concept ID: LB-062
Target Audience: Interior designers and boutique hoteliers aged 28–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a warm boutique powder room (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` turns a knurled brushed-brass wall valve smoothly, sending clear water cascading softly across a glowing translucent honey-onyx stone basin (`@PRODUCT_REFERENCE`).

## Creative Objective

Highlight translucent natural onyx stone veining illuminated by warm ambient light.

## Why This Concept Works

Translucent honey onyx glowing gently under running clear water looks sculptural and rare.

## Visual Hook

Clear cool water glides across glowing translucent honey-onyx stone ripples in soft warm riad light.

## Required References

- `@PERSON_REFERENCE`: Guest's hands (`@PERSON_REFERENCE`) wearing a clean rolled white linen cuff.
- `@PRODUCT_REFERENCE`: Carved translucent honey-onyx stone architectural vessel basin (`@PRODUCT_REFERENCE`) with wall-mounted brushed-brass spout.
- `@LOCATION_REFERENCE`: Warm sunlit boutique riad stone powder room (`@LOCATION_REFERENCE`) with subtle limewash walls.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Guest's hands (`@PERSON_REFERENCE`) wearing a clean rolled white linen cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit boutique riad stone powder room (`@LOCATION_REFERENCE`) with subtle limewash walls)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Carved translucent honey-onyx stone architectural vessel basin (`@PRODUCT_REFERENCE`) with wall-mounted brushed-brass spout)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` turns the knurled brushed-brass valve smoothly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear water streams calmly into `@PRODUCT_REFERENCE`, catching warm amber honey-onyx stone translucency.

## Main Production Prompt

### A. Video Objective
Highlight translucent natural onyx stone veining illuminated by warm ambient light.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Guest's hands (`@PERSON_REFERENCE`) wearing a clean rolled white linen cuff interacting gracefully with Carved translucent honey-onyx stone architectural vessel basin (`@PRODUCT_REFERENCE`) with wall-mounted brushed-brass spout.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit boutique riad stone powder room (`@LOCATION_REFERENCE`) with subtle limewash walls. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at basin rim height, 24fps.

### F. Lighting
Warm 3400K concealed stone under-glow + soft morning riad window bounce.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` turns the knurled brushed-brass valve smoothly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear water streams calmly into `@PRODUCT_REFERENCE`, catching warm amber honey-onyx stone translucency.

### H. Audio
Crisp brass valve turn, soothing soft water flow over polished stone, and quiet riad room stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh white fluorescent glare, garbled soap bottle text, plastic chrome faucets, or distorted fingers.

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
