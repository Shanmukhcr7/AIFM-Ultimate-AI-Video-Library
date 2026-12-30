# BS-017: The Breathable Mesh Cushion Compact Mirror Tap

Category: Beauty and Skincare Advertisements
Subcategory: Complexion & Base Makeup
Concept ID: BS-017
Target Audience: K-beauty & radiant-base makeup buyers aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit dressing table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flips open a sleek matte-ivory mesh cushion compact (`@PRODUCT_REFERENCE`), taps the plush puff gently onto the fine mesh, and blends a sheer veil onto her cheek.

## Creative Objective

Show weightless second-skin mesh-cushion dispersion and portable mirror elegance.

## Why This Concept Works

Pressing a clean rubycell puff into a fresh micro-mesh cushion is pure K-beauty ASMR.

## Visual Hook

Fingertips press a plush rubycell puff lightly into an ultra-fine micro-mesh cushion—picking up a whisper-thin veil of radiant serum base.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with fresh natural skin texture holding an open compact.
- `@PRODUCT_REFERENCE`: Sleek minimalist matte-ivory magnetic cushion foundation compact (`@PRODUCT_REFERENCE`) with ultra-fine micro-mesh screen and plush rubycell puff.
- `@LOCATION_REFERENCE`: Sunlit minimalist café-window dressing table (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with fresh natural skin texture holding an open compact)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist café-window dressing table (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek minimalist matte-ivory magnetic cushion foundation compact (`@PRODUCT_REFERENCE`) with ultra-fine micro-mesh screen and plush rubycell puff)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the clean plush puff lightly onto the micro-mesh screen of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the puff lightly across her cheek, evening redness effortlessly into natural satin skin.

## Main Production Prompt

### A. Video Objective
Show weightless second-skin mesh-cushion dispersion and portable mirror elegance.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with fresh natural skin texture holding an open compact applying/demonstrating Sleek minimalist matte-ivory magnetic cushion foundation compact (`@PRODUCT_REFERENCE`) with ultra-fine micro-mesh screen and plush rubycell puff.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist café-window dressing table (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime shifting smoothly from open compact mesh to cheek tap, 24fps.

### F. Lighting
Bright crisp morning daylight (5100K) preserving realistic skin texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` presses the clean plush puff lightly onto the micro-mesh screen of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the puff lightly across her cheek, evening redness effortlessly into natural satin skin.

### H. Audio
Crisp compact hinge click, soft plush rubycell puff pat-pat, and quiet morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick cakey mask-like paste, garbled compact mirror stickers, extra fingers, or blurred skin filter.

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
- **Duration:** 10 seconds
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
