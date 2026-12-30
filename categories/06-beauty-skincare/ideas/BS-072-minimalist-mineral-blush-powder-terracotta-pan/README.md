# BS-072: The Baked Terracotta Mineral Blush Dome Swirl

Category: Beauty and Skincare Advertisements
Subcategory: Color Cosmetics & Cheek
Concept ID: BS-072
Target Audience: Clean-makeup buyers aged 20–52
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit travertine vanity (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` swirls a fluffy rounded brush gently across a marbled terracotta-rose baked mineral blush dome (`@PRODUCT_REFERENCE`), picking up silky luminous pigment.

## Creative Objective

Showcase artisanal Italian baked-mineral marbling and silk-smooth texture.

## Why This Concept Works

Marbled baked mineral domes swirling under a soft brush look jewel-like and rich.

## Visual Hook

Macro close-up of a fluffy blush brush swirling smoothly across a marbled terracotta-rose Italian baked mineral dome.

## Required References

- `@PERSON_REFERENCE`: Makeup artist's hand (`@PERSON_REFERENCE`) wearing a clean cream knit cuff.
- `@PRODUCT_REFERENCE`: Domed Italian baked terracotta-rose mineral blush compact (`@PRODUCT_REFERENCE`) marbled with subtle warm ivory mineral veins.
- `@LOCATION_REFERENCE`: Sunlit travertine vanity table (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Makeup artist's hand (`@PERSON_REFERENCE`) wearing a clean cream knit cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit travertine vanity table (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Domed Italian baked terracotta-rose mineral blush compact (`@PRODUCT_REFERENCE`) marbled with subtle warm ivory mineral veins)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up framing the swirling marbled terracotta-and-ivory dome of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the fluffy blush brush sweeps smoothly across the dome picking up soft radiant pigment with zero chalky fallout.

## Main Production Prompt

### A. Video Objective
Showcase artisanal Italian baked-mineral marbling and silk-smooth texture.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Makeup artist's hand (`@PERSON_REFERENCE`) wearing a clean cream knit cuff applying/demonstrating Domed Italian baked terracotta-rose mineral blush compact (`@PRODUCT_REFERENCE`) marbled with subtle warm ivory mineral veins.

### D. Environment, Physical Geography & Prop Continuity
Sunlit travertine vanity table (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked above the open compact dome, 24fps.

### F. Lighting
Warm crisp morning sunlight (4800K) grazing marbled terracotta mineral dome.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up framing the swirling marbled terracotta-and-ivory dome of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the fluffy blush brush sweeps smoothly across the dome picking up soft radiant pigment with zero chalky fallout.

### H. Audio
Whisper-soft bristle swirl across baked mineral dome and quiet morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cracked shattered powder pan, garbled compact mirror lettering, chunky glitter, or distorted fingers.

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
