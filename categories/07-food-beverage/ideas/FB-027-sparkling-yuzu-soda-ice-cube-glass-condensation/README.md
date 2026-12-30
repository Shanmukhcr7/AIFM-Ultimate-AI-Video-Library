# FB-027: The Chilled Japanese Yuzu Citrus Fizz Glass

Category: Food and Beverage Commercials
Subcategory: Craft Sodas & Refreshers
Concept ID: FB-027
Target Audience: Beverage explorers and summer drink buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Sitting in crisp afternoon sunlight on a cedar veranda (`@LOCATION_REFERENCE`), a frost-beaded glass of sparkling golden yuzu soda (`@PRODUCT_REFERENCE`) shimmers with rising micro-bubbles and fresh citrus oils.

## Creative Objective

Make crisp citrus refreshment and icy cold condensation palpable.

## Why This Concept Works

Macro fizz + frost beads + bright golden citrus peel in afternoon sun screams instant thirst relief.

## Visual Hook

Macro condensation droplets bead down crystal glass as golden yuzu citrus bubbles race cleanly past a clear ice block.

## Required References

- `@PRODUCT_REFERENCE`: Frost-beaded crystal highball glass (`@PRODUCT_REFERENCE`) filled with pale-gold sparkling Japanese yuzu citrus soda, hand-carved ice block, and twisted fresh yuzu peel.
- `@LOCATION_REFERENCE`: Sunlit dark cedarwood summer veranda table (`@LOCATION_REFERENCE`) with soft afternoon leaf shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (food/beverage texture-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit dark cedarwood summer veranda table (`@LOCATION_REFERENCE`) with soft afternoon leaf shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Frost-beaded crystal highball glass (`@PRODUCT_REFERENCE`) filled with pale-gold sparkling Japanese yuzu citrus soda, hand-carved ice block, and twisted fresh yuzu peel)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of crystal water droplets beading along `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, sparkling golden yuzu bubbles stream steadily upward past the clear ice block and citrus peel.

## Main Production Prompt

### A. Video Objective
Make crisp citrus refreshment and icy cold condensation palpable.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Frost-beaded crystal highball glass (`@PRODUCT_REFERENCE`) filled with pale-gold sparkling Japanese yuzu citrus soda, hand-carved ice block, and twisted fresh yuzu peel.

### D. Environment, Physical Geography & Prop Continuity
Sunlit dark cedarwood summer veranda table (`@LOCATION_REFERENCE`) with soft afternoon leaf shadows. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime gliding gently past the frost-beaded glass wall, 24fps.

### F. Lighting
Warm 4600K afternoon sunbeams backlighting golden yuzu bubbles and crystal condensation.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of crystal water droplets beading along `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, sparkling golden yuzu bubbles stream steadily upward past the clear ice block and citrus peel.

### H. Audio
Crisp refreshing citrus fizz effervescence, gentle ice shift clink, and warm afternoon breeze. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap plastic bottle, cloudy lukewarm water, garbled soda can text, or messy table puddles.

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
