# BS-001: The Frosted-Glass Hyaluronic Serum Cheekbone Dew Drop

Category: Beauty and Skincare Advertisements
Subcategory: Hydrating Serums & Glass Skin
Concept ID: BS-001
Target Audience: Skincare enthusiasts and dewy-skin shoppers aged 18–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In crisp morning window light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` hovers a glass pipette (`@PRODUCT_REFERENCE`) above her cheekbone and releases one clear dewy hyaluronic drop that glides smoothly across natural skin.

## Creative Objective

Show authentic non-filtered glass-skin hydration and lightweight serum viscosity.

## Why This Concept Works

Macro serum drops landing on real visible skin texture build immediate skincare trust.

## Visual Hook

Extreme macro of a crystal-clear viscous serum droplet landing gently on natural sunlit cheekbone pores—zero plastic skin filters.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with natural luminous skin pores, slicked-back hair, and clean ivory linen wrap.
- `@PRODUCT_REFERENCE`: Minimalist frosted-glass skincare serum bottle (`@PRODUCT_REFERENCE`) with sleek silver-collared glass pipette releasing one crystal-clear viscous hyaluronic droplet.
- `@LOCATION_REFERENCE`: Sunlit minimalist travertine bathroom vanity (`@LOCATION_REFERENCE`) bathed in crisp morning window sunbeams.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with natural luminous skin pores, slicked-back hair, and clean ivory linen wrap)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist travertine bathroom vanity (`@LOCATION_REFERENCE`) bathed in crisp morning window sunbeams)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist frosted-glass skincare serum bottle (`@PRODUCT_REFERENCE`) with sleek silver-collared glass pipette releasing one crystal-clear viscous hyaluronic droplet)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` squeezes the glass pipette tip of `@PRODUCT_REFERENCE`, forming one crystal-clear drop.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the clear droplet lands softly on her sunlit cheekbone and glides smoothly downward before fingertips tap it in.

## Main Production Prompt

### A. Video Objective
Show authentic non-filtered glass-skin hydration and lightweight serum viscosity.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with natural luminous skin pores, slicked-back hair, and clean ivory linen wrap applying/demonstrating Minimalist frosted-glass skincare serum bottle (`@PRODUCT_REFERENCE`) with sleek silver-collared glass pipette releasing one crystal-clear viscous hyaluronic droplet.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist travertine bathroom vanity (`@LOCATION_REFERENCE`) bathed in crisp morning window sunbeams. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked at cheekbone-to-pipette height, 24fps.

### F. Lighting
Warm crisp morning window light (4900K) catching translucent serum refraction and natural skin glow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` squeezes the glass pipette tip of `@PRODUCT_REFERENCE`, forming one crystal-clear drop.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the clear droplet lands softly on her sunlit cheekbone and glides smoothly downward before fingertips tap it in.

### H. Audio
Subtle gentle glass dropper air squeak and quiet serene morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid airbrushed waxy CGI plastic skin, garbled bottle label text, extra fingers, or messy dripping puddles.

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
