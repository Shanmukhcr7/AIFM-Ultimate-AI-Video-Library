# BS-033: The Translucent Water-Gel Cream Dew Burst

Category: Beauty and Skincare Advertisements
Subcategory: Lightweight Gel Moisturizers
Concept ID: BS-033
Target Audience: Combination & humid-climate skincare buyers aged 18–42
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Above a bright white stone vanity (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides one fingertip through a dollop of translucent water-gel cream (`@PRODUCT_REFERENCE`) on the back of her hand, watching it break cleanly into weightless water droplets.

## Creative Objective

Prove breathable oil-free water-burst hydration for humid summer skin.

## Why This Concept Works

Gel-to-water-droplet texture breaks visibly communicate cooling weightlessness.

## Visual Hook

Extreme macro of a cooling translucent water-gel dollop melting instantly into micro-water droplets across the back of the hand.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with natural skin texture in bright morning light.
- `@PRODUCT_REFERENCE`: Cooling translucent aquamarine-tinted oil-free water-gel moisturizer (`@PRODUCT_REFERENCE`) bursting smoothly into weightless water droplets on the back of the hand.
- `@LOCATION_REFERENCE`: Bright sunlit minimalist white stone vanity (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with natural skin texture in bright morning light)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit minimalist white stone vanity (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cooling translucent aquamarine-tinted oil-free water-gel moisturizer (`@PRODUCT_REFERENCE`) bursting smoothly into weightless water droplets on the back of the hand)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up showing a glossy translucent dollop of `@PRODUCT_REFERENCE` resting cleanly on the back of `@PERSON_REFERENCE`'s hand.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, one gentle fingertip sweep breaks the gel into crisp glistening cooling water beads.

## Main Production Prompt

### A. Video Objective
Prove breathable oil-free water-burst hydration for humid summer skin.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with natural skin texture in bright morning light applying/demonstrating Cooling translucent aquamarine-tinted oil-free water-gel moisturizer (`@PRODUCT_REFERENCE`) bursting smoothly into weightless water droplets on the back of the hand.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit minimalist white stone vanity (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on the back of the hand, 24fps.

### F. Lighting
Crisp bright morning daylight (5200K) sparkling on translucent gel and micro-water beads.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up showing a glossy translucent dollop of `@PRODUCT_REFERENCE` resting cleanly on the back of `@PERSON_REFERENCE`'s hand.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, one gentle fingertip sweep breaks the gel into crisp glistening cooling water beads.

### H. Audio
Subtle fresh water-gel glide and quiet bright morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick greasy white butter paste, garbled jar text, extra fingers, or blurred skin.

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

- **Formula:** `[CHARACTER/PRODUCT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking natural skin texture, pore detail, and packaging geometry before video generation prevents plastic skin smoothing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth precision slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/product and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form clean-beauty & skincare commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
