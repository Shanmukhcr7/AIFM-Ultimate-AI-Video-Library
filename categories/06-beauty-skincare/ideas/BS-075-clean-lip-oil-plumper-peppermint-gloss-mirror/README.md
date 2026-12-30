# BS-075: The Translucent Rose-Gold Lip Plumping Gloss Mirror

Category: Beauty and Skincare Advertisements
Subcategory: Lip Color & Shine
Concept ID: BS-075
Target Audience: Makeup lovers aged 16–40
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In bright crisp daylight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides a flexible silicone paddle dipped in crystal-clear rose-gold lip gloss (`@PRODUCT_REFERENCE`) smoothly across her lips, creating luminous plump reflection.

## Creative Objective

Show hygienic wipe-clean silicone applicator and glass-like non-sticky shine.

## Why This Concept Works

Silicone-paddle lip gloss sweeps look ultra-clean and modern on macro beauty feeds.

## Visual Hook

A sleek flexible silicone paddle sweeps crystal-clear rose-gold botanical gloss across lips for instant mirror-glass fullness.

## Required References

- `@PERSON_REFERENCE`: Model's lower face (`@PERSON_REFERENCE`) with natural hydrated skin texture.
- `@PRODUCT_REFERENCE`: Crystal-clear rose-gold micro-shimmer botanical lip oil gloss (`@PRODUCT_REFERENCE`) smoothed across lips with a sleek flat silicone paddle.
- `@LOCATION_REFERENCE`: Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model's lower face (`@PERSON_REFERENCE`) with natural hydrated skin texture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crystal-clear rose-gold micro-shimmer botanical lip oil gloss (`@PRODUCT_REFERENCE`) smoothed across lips with a sleek flat silicone paddle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches the crystal-coated silicone paddle (`@PRODUCT_REFERENCE`) gently to her lower lip.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the paddle glides smoothly side-to-side leaving a luminous mirror-glass rose-gold sheen.

## Main Production Prompt

### A. Video Objective
Show hygienic wipe-clean silicone applicator and glass-like non-sticky shine.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model's lower face (`@PERSON_REFERENCE`) with natural hydrated skin texture applying/demonstrating Crystal-clear rose-gold micro-shimmer botanical lip oil gloss (`@PRODUCT_REFERENCE`) smoothed across lips with a sleek flat silicone paddle.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm extreme macro locked on lips and silicone paddle, 24fps.

### F. Lighting
Bright clean daylight (5100K) catching mirror-glass lip gloss reflection.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` touches the crystal-coated silicone paddle (`@PRODUCT_REFERENCE`) gently to her lower lip.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the paddle glides smoothly side-to-side leaving a luminous mirror-glass rose-gold sheen.

### H. Audio
Serene quiet studio room tone. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid sticky stringy glue strands, chunky craft glitter, garbled wand logos, or distorted teeth.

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
