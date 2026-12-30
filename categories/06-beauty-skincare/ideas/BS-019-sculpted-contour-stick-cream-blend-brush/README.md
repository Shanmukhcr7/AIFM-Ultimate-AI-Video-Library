# BS-019: The Cool-Taupe Cream Contour Kabuki Blend

Category: Beauty and Skincare Advertisements
Subcategory: Complexion & Sculpting
Concept ID: BS-019
Target Audience: Makeup lovers and sculpting-product buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In crisp studio daylight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sweeps a dense angled kabuki brush upward across a single cool-taupe cream contour stripe (`@PRODUCT_REFERENCE`), diffusing it into natural soft cheekbone shadow.

## Creative Objective

Show non-orange cool-taupe undertone and effortless streak-free cream blending.

## Why This Concept Works

Cool-taupe (non-muddy, non-orange) cream contour blending in 2 sweeps is a top beauty-tutorial hook.

## Visual Hook

One cool-taupe cream contour stripe melts upward in two angled kabuki brush sweeps—creating effortless natural bone-structure shadow.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with natural skin texture and pinned-back hair.
- `@PRODUCT_REFERENCE`: Matte cool-taupe cream contour stick (`@PRODUCT_REFERENCE`) blended seamlessly upward along the cheekbone hollow using a dense angled vegan kabuki brush.
- `@LOCATION_REFERENCE`: Crisp sunlit studio vanity mirror (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with natural skin texture and pinned-back hair)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp sunlit studio vanity mirror (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte cool-taupe cream contour stick (`@PRODUCT_REFERENCE`) blended seamlessly upward along the cheekbone hollow using a dense angled vegan kabuki brush)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up showing one clean cool-taupe cream stripe of `@PRODUCT_REFERENCE` beneath the cheekbone.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the dense angled kabuki brush sweeps smoothly upward, melting the cream into soft realistic shadow.

## Main Production Prompt

### A. Video Objective
Show non-orange cool-taupe undertone and effortless streak-free cream blending.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with natural skin texture and pinned-back hair applying/demonstrating Matte cool-taupe cream contour stick (`@PRODUCT_REFERENCE`) blended seamlessly upward along the cheekbone hollow using a dense angled vegan kabuki brush.

### D. Environment, Physical Geography & Prop Continuity
Crisp sunlit studio vanity mirror (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at cheek height, 24fps.

### F. Lighting
Clean neutral studio window light (5200K) preserving true cool-taupe shadow tone.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up showing one clean cool-taupe cream stripe of `@PRODUCT_REFERENCE` beneath the cheekbone.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the dense angled kabuki brush sweeps smoothly upward, melting the cream into soft realistic shadow.

### H. Audio
Soft plush synthetic kabuki bristle sweep on skin and quiet studio stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh muddy orange streaks, patchy unblended lines, extra brushes, or distorted fingers.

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
