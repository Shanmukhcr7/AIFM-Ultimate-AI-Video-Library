# FB-006: The Nitro Cold Brew Velvety Cascade Glass

Category: Food and Beverage Commercials
Subcategory: Specialty Coffee & Cold Drinks
Concept ID: FB-006
Target Audience: Coffee lovers and café patrons aged 18–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing on a sunlit dark-oak coffee bar (`@LOCATION_REFERENCE`), a freshly drawn glass of nitro cold brew (`@PRODUCT_REFERENCE`) cascades steadily downward in mesmerizing golden-tan waves before settling into a thick creamy head.

## Creative Objective

Visualize creamy nitrogen-infused mouthfeel with zero added dairy.

## Why This Concept Works

The reverse waterfall cascade of nitro cold brew is one of beverage marketing's purest visual spectacles.

## Visual Hook

Macro close-up of thousands of creamy tan nitrogen micro-bubbles cascading downward in velvety slow motion—forming a stout-like crema cap.

## Required References

- `@PRODUCT_REFERENCE`: Tall crystal-clear Pilsner-style glass (`@PRODUCT_REFERENCE`) filled with fresh-poured nitro cold brew coffee cascading downward in velvety tan-to-obsidian micro-bubbles.
- `@LOCATION_REFERENCE`: Sunlit dark-oak specialty coffee bar counter (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (food/beverage texture-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit dark-oak specialty coffee bar counter (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tall crystal-clear Pilsner-style glass (`@PRODUCT_REFERENCE`) filled with fresh-poured nitro cold brew coffee cascading downward in velvety tan-to-obsidian micro-bubbles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of `@PRODUCT_REFERENCE` filled with swirling caramel-tan nitro micro-bubbles surging rapidly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the golden cascade settles cleanly from bottom up into deep obsidian coffee topped by thick velvety crema.

## Main Production Prompt

### A. Video Objective
Visualize creamy nitrogen-infused mouthfeel with zero added dairy.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Tall crystal-clear Pilsner-style glass (`@PRODUCT_REFERENCE`) filled with fresh-poured nitro cold brew coffee cascading downward in velvety tan-to-obsidian micro-bubbles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit dark-oak specialty coffee bar counter (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at glass midpoint, 24fps.

### F. Lighting
Warm 4700K morning café side-light illuminating velvety swirling tan micro-bubbles.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of `@PRODUCT_REFERENCE` filled with swirling caramel-tan nitro micro-bubbles surging rapidly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the golden cascade settles cleanly from bottom up into deep obsidian coffee topped by thick velvety crema.

### H. Audio
Subtle delicate effervescent micro-bubble fizz and quiet morning café stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant fizzy soda bubbles, plastic takeaway cup, garbled glass logos, or messy coffee spills.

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
