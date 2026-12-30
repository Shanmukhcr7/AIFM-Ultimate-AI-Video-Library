# LB-089: The Hand-Forged Brass & Olivewood Cheese Service

Category: Luxury Brand Commercials
Subcategory: Culinary Craft & Entertaining
Concept ID: LB-089
Target Audience: Gourmet hosts and heirloom kitchenware buyers aged 28–62
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit vineyard stone table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses a forged Damascus cheese knife cleanly into aged Parmigiano resting atop a swirling-grain live-edge olivewood board (`@PRODUCT_REFERENCE`).

## Creative Objective

Show heirloom forged culinary hardware and organic olivewood grain beauty.

## Why This Concept Works

Crystalline aged cheese breaking cleanly on swirling olivewood in golden vineyard sun triggers instant warmth.

## Visual Hook

Afternoon vineyard light catches rich swirling olivewood grain as a forged Damascus blade breaks cleanly through crystalline aged cheese.

## Required References

- `@PERSON_REFERENCE`: Host's hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen sleeve.
- `@PRODUCT_REFERENCE`: Hand-carved live-edge aged olivewood serving board (`@PRODUCT_REFERENCE`) paired with a forged brushed-brass and Damascus steel cheese knife slicing aged Parmigiano chunks.
- `@LOCATION_REFERENCE`: Sunlit outdoor stone vineyard table at late afternoon (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Host's hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit outdoor stone vineyard table at late afternoon (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-carved live-edge aged olivewood serving board (`@PRODUCT_REFERENCE`) paired with a forged brushed-brass and Damascus steel cheese knife slicing aged Parmigiano chunks)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the forged point of `@PRODUCT_REFERENCE`'s knife gently into crystalline aged cheese.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the aged cheese breaks cleanly into rustic crystalline chunks atop the swirling olivewood grain.

## Main Production Prompt

### A. Video Objective
Show heirloom forged culinary hardware and organic olivewood grain beauty.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Host's hand (`@PERSON_REFERENCE`) wearing a clean rolled natural linen sleeve interacting gracefully with Hand-carved live-edge aged olivewood serving board (`@PRODUCT_REFERENCE`) paired with a forged brushed-brass and Damascus steel cheese knife slicing aged Parmigiano chunks.

### D. Environment, Physical Geography & Prop Continuity
Sunlit outdoor stone vineyard table at late afternoon (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at board height, 24fps.

### F. Lighting
Warm 4300K late-afternoon vineyard sunlight grazing swirling olivewood and folded Damascus steel.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the forged point of `@PRODUCT_REFERENCE`'s knife gently into crystalline aged cheese.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the aged cheese breaks cleanly into rustic crystalline chunks atop the swirling olivewood grain.

### H. Audio
Crisp dry crystalline cheese crackle, soft wooden board tap, and quiet afternoon vineyard breeze. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap plastic cutting mat, garbled wine bottle labels, messy crumbs everywhere, or distorted fingers.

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
