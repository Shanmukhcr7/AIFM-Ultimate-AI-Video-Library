# FB-048: The Soft Matcha Daifuku Mochi Strawberry Cross-Section

Category: Food and Beverage Commercials
Subcategory: Japanese Confectionery
Concept ID: FB-048
Target Audience: Dessert explorers and Japanese sweets fans aged 16–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit pale-hinoki table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` parts a pillow-soft matcha-dusted daifuku mochi (`@PRODUCT_REFERENCE`) cleanly in half, revealing sweet ivory anko and a vibrant ruby strawberry center.

## Creative Objective

Showcase pillowy mochi chewiness and jewel-like fruit cross-section.

## Why This Concept Works

Strawberry daifuku cross-section reveals consistently go viral across dessert Reels.

## Visual Hook

A taut silk thread or fine blade parts pillow-soft matcha mochi cleanly—unveiling ivory bean paste and a fresh ruby strawberry core.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a clean cream cotton cuff.
- `@PRODUCT_REFERENCE`: Pillow-soft pale-jade matcha-dusted mochi daifuku (`@PRODUCT_REFERENCE`) sliced cleanly in half to reveal sweet white bean paste cradling a fresh ruby strawberry.
- `@LOCATION_REFERENCE`: Sunlit pale-hinoki wooden tea table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a clean cream cotton cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pale-hinoki wooden tea table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Pillow-soft pale-jade matcha-dusted mochi daifuku (`@PRODUCT_REFERENCE`) sliced cleanly in half to reveal sweet white bean paste cradling a fresh ruby strawberry)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of the powdery pale-jade pillowy dome of `@PRODUCT_REFERENCE` on hinoki wood.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, both halves ease smoothly apart revealing smooth ivory paste and a glistening ruby strawberry heart.

## Main Production Prompt

### A. Video Objective
Showcase pillowy mochi chewiness and jewel-like fruit cross-section.

### B. Visual Style
Photorealistic 24fps culinary commercial aesthetic, 9:16 framing, natural appetizing color, realistic liquid/crumb/steam physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a clean cream cotton cuff preparing/serving Pillow-soft pale-jade matcha-dusted mochi daifuku (`@PRODUCT_REFERENCE`) sliced cleanly in half to reveal sweet white bean paste cradling a fresh ruby strawberry.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pale-hinoki wooden tea table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on the mochi, 24fps.

### F. Lighting
Soft morning window light (5000K) illuminating powdery jade matcha and ruby strawberry core.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of the powdery pale-jade pillowy dome of `@PRODUCT_REFERENCE` on hinoki wood.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, both halves ease smoothly apart revealing smooth ivory paste and a glistening ruby strawberry heart.

### H. Audio
Whisper-soft delicate mochi part and serene quiet morning tea-room stillness. No music.

### I. Ending
Final frame holds clean appetizing culinary hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid hard dry chalk rock, messy squished strawberry jam, garbled box labels, or distorted fingers.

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
