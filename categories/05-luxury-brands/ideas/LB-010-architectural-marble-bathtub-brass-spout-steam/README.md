# LB-010: The Carved Calacatta Marble Bath & Brushed-Brass Fill

Category: Luxury Brand Commercials
Subcategory: Luxury Interiors & Wellness
Concept ID: LB-010
Target Audience: Luxury homeowners, architects, and boutique hotel guests aged 28–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a serene private spa suite (`@LOCATION_REFERENCE`), a floor-mounted unlacquered brushed-brass spout pours a laminar crystal stream into a carved Calacatta marble soaking tub (`@PRODUCT_REFERENCE`) amidst soft morning steam.

## Creative Objective

Sell quiet architectural wellness and natural stone-and-brass materiality.

## Why This Concept Works

Laminar water pouring into monolithic veined marble in morning steam is pure Pinterest/Reels sanctuary.

## Visual Hook

Crystal-clear warm water arcs silently from minimalist brushed brass into a monolithic carved Calacatta marble tub as delicate morning steam rises.

## Required References

- `@PRODUCT_REFERENCE`: Monolithic hand-carved Italian Calacatta gold-veined marble soaking tub (`@PRODUCT_REFERENCE`) paired with floor-mounted minimalist unlacquered brushed-brass spout.
- `@LOCATION_REFERENCE`: Serene sunlit travertine private spa suite (`@LOCATION_REFERENCE`) overlooking misty morning cypress trees.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Serene sunlit travertine private spa suite (`@LOCATION_REFERENCE`) overlooking misty morning cypress trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Monolithic hand-carved Italian Calacatta gold-veined marble soaking tub (`@PRODUCT_REFERENCE`) paired with floor-mounted minimalist unlacquered brushed-brass spout)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm slider shot focusing on the minimalist brushed-brass spout pouring a glassy crystal stream into `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle ripples cross the warm clear water inside the Calacatta tub as fine sunlit steam curls peacefully upward.

## Main Production Prompt

### A. Video Objective
Sell quiet architectural wellness and natural stone-and-brass materiality.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Monolithic hand-carved Italian Calacatta gold-veined marble soaking tub (`@PRODUCT_REFERENCE`) paired with floor-mounted minimalist unlacquered brushed-brass spout.

### D. Environment, Physical Geography & Prop Continuity
Serene sunlit travertine private spa suite (`@LOCATION_REFERENCE`) overlooking misty morning cypress trees. Fixed spatial positions throughout.

### E. Cinematography
50mm slow tripod slider gliding past the brushed-brass spout toward rising steam, 24fps.

### F. Lighting
Soft morning window sunbeams (4700K) illuminating delicate rising bath steam and warm gold marble veins.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm slider shot focusing on the minimalist brushed-brass spout pouring a glassy crystal stream into `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle ripples cross the warm clear water inside the Calacatta tub as fine sunlit steam curls peacefully upward.

### H. Audio
Soothing laminar warm water fill sound and serene morning sanctuary stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant soapy bubble foam, chrome plastic faucets, crooked marble veins, or harsh bathroom fluorescents.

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
