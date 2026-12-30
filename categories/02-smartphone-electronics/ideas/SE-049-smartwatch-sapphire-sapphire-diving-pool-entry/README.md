# SE-049: The Titanium Dive Smartwatch Crystal-Pool Immersion

Category: Smartphone and Electronics Advertisements
Subcategory: Wearables & Smartwatches
Concept ID: SE-049
Target Audience: Swimmers, triathletes, and outdoor adventurers aged 22–48
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At the edge of a sunlit turquoise pool (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` plunges their wrist wearing a 49mm titanium dive smartwatch (`@PRODUCT_REFERENCE`) cleanly beneath the water surface through shimmering caustic light.

## Creative Objective

Showcase sapphire crystal clarity, ocean-strap security, and 100m water readiness.

## Why This Concept Works

Clean underwater caustic light on brushed titanium and air bubbles instantly sells aquatic durability.

## Visual Hook

A wrist wearing a brushed-titanium dive watch plunges cleanly beneath sunlit turquoise pool water surrounded by sparkling air bubbles.

## Required References

- `@PERSON_REFERENCE`: Swimmer's forearm (`@PERSON_REFERENCE`) with clean natural water droplets on skin.
- `@PRODUCT_REFERENCE`: 49mm brushed-titanium rugged smartwatch (`@PRODUCT_REFERENCE`) with raised sapphire bezel, fluoroelastomer ocean strap, and dark unlit display.
- `@LOCATION_REFERENCE`: Sunlit crystal-clear turquoise lap pool surface (`@LOCATION_REFERENCE`) with shimmering caustic light rays.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Swimmer's forearm (`@PERSON_REFERENCE`) with clean natural water droplets on skin)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit crystal-clear turquoise lap pool surface (`@LOCATION_REFERENCE`) with shimmering caustic light rays)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (49mm brushed-titanium rugged smartwatch (`@PRODUCT_REFERENCE`) with raised sapphire bezel, fluoroelastomer ocean strap, and dark unlit display)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Half-submerged 50mm angle as `@PERSON_REFERENCE` lowers their wrist wearing `@PRODUCT_REFERENCE` cleanly through the sunlit turquoise surface.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` glides steadily underwater trailing tiny silver air bubbles as bright caustics shimmer across the titanium case.

## Main Production Prompt

### A. Video Objective
Showcase sapphire crystal clarity, ocean-strap security, and 100m water readiness.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Swimmer's forearm (`@PERSON_REFERENCE`) with clean natural water droplets on skin interacting naturally with 49mm brushed-titanium rugged smartwatch (`@PRODUCT_REFERENCE`) with raised sapphire bezel, fluoroelastomer ocean strap, and dark unlit display.

### D. Environment, Physical Geography & Prop Continuity
Sunlit crystal-clear turquoise lap pool surface (`@LOCATION_REFERENCE`) with shimmering caustic light rays. Fixed spatial positions throughout.

### E. Cinematography
50mm split-level / underwater housing cinema shot at 24fps, crisp water clarity.

### F. Lighting
Bright overhead sunlight (5600K) refracting crisp turquoise water caustics across titanium bezel.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Half-submerged 50mm angle as `@PERSON_REFERENCE` lowers their wrist wearing `@PRODUCT_REFERENCE` cleanly through the sunlit turquoise surface.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` glides steadily underwater trailing tiny silver air bubbles as bright caustics shimmer across the titanium case.

### H. Audio
Crisp water-entry plunge splash followed by muffled calm underwater bubble hush. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled glowing watch face numbers underwater, melted watch strap, extra crown buttons, or murky water.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
