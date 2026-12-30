# BS-038: The Champagne Liquid Luminizer Cheekbone Light

Category: Beauty and Skincare Advertisements
Subcategory: Luminizers & Radiant Makeup
Concept ID: BS-038
Target Audience: Dewy-makeup lovers aged 18–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Turning calmly toward a golden-hour window (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps one sheer drop of champagne liquid luminizer (`@PRODUCT_REFERENCE`) cleanly along her upper cheekbone, creating a lit-from-within candlelit glow.

## Creative Objective

Show refined micro-pearl lit-from-within radiance with zero visible glitter.

## Why This Concept Works

Slow head turns into golden window light immediately prove subtle non-glittery highlight.

## Visual Hook

Fingertips tap micro-pearl champagne luminizer across the upper cheekbone—catching golden sunset rays with zero chunky glitter.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with natural skin pores turning gently toward sunlight.
- `@PRODUCT_REFERENCE`: Micro-pearl champagne liquid luminizer serum (`@PRODUCT_REFERENCE`) tapped along the upper cheekbone catching natural golden-hour light.
- `@LOCATION_REFERENCE`: Sunlit golden-hour bedroom window (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with natural skin pores turning gently toward sunlight)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit golden-hour bedroom window (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Micro-pearl champagne liquid luminizer serum (`@PRODUCT_REFERENCE`) tapped along the upper cheekbone catching natural golden-hour light)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` taps a tiny pearl of `@PRODUCT_REFERENCE` gently onto her high cheekbone.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns slightly toward the golden window as her cheekbone catches a seamless liquid-pearl gleam.

## Main Production Prompt

### A. Video Objective
Show refined micro-pearl lit-from-within radiance with zero visible glitter.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with natural skin pores turning gently toward sunlight applying/demonstrating Micro-pearl champagne liquid luminizer serum (`@PRODUCT_REFERENCE`) tapped along the upper cheekbone catching natural golden-hour light.

### D. Environment, Physical Geography & Prop Continuity
Sunlit golden-hour bedroom window (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at cheekbone height, 24fps.

### F. Lighting
Warm 4100K golden-hour window side-light catching seamless champagne sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` taps a tiny pearl of `@PRODUCT_REFERENCE` gently onto her high cheekbone.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns slightly toward the golden window as her cheekbone catches a seamless liquid-pearl gleam.

### H. Audio
Subtle gentle fingertip tap and serene golden-hour room stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid chunky disco glitter flakes, harsh metallic silver stripe, extra fingers, or blurred skin filter.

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
