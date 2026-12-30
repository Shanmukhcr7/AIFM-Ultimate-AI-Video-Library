# BS-009: The Ultra-Fine Rosewater Hydrosol Mist Cloud

Category: Beauty and Skincare Advertisements
Subcategory: Facial Mists & Toners
Concept ID: BS-009
Target Audience: Skincare lovers and travel beauty buyers aged 18–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in crisp morning sunbeams (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` closes her eyes calmly and mists an ultra-fine cloud of Damascus rosewater (`@PRODUCT_REFERENCE`) smoothly across her face.

## Creative Objective

Prove ultra-fine micro-atomizer dispersion rather than heavy soaking water squirts.

## Why This Concept Works

Backlit micro-mist halos look dreamy and immediately prove nozzle quality.

## Visual Hook

Backlit morning sunbeams turn an ultra-fine rosewater mist spray into a weightless glittering halo around serene closed eyes.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a clean white spa headband with eyes softly closed.
- `@PRODUCT_REFERENCE`: Tall frosted pale-blush glass facial mist bottle (`@PRODUCT_REFERENCE`) spraying an ultra-fine weightless cloud of pure Damascus rosewater hydrosol.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom window (`@LOCATION_REFERENCE`) with warm morning rays.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a clean white spa headband with eyes softly closed)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom window (`@LOCATION_REFERENCE`) with warm morning rays)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tall frosted pale-blush glass facial mist bottle (`@PRODUCT_REFERENCE`) spraying an ultra-fine weightless cloud of pure Damascus rosewater hydrosol)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm profile as `@PERSON_REFERENCE` raises `@PRODUCT_REFERENCE` smoothly at arm's length and closes her eyes calmly.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, one crisp atomizer press releases a weightless sunlit mist cloud that settles gently over dewy skin.

## Main Production Prompt

### A. Video Objective
Prove ultra-fine micro-atomizer dispersion rather than heavy soaking water squirts.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a clean white spa headband with eyes softly closed applying/demonstrating Tall frosted pale-blush glass facial mist bottle (`@PRODUCT_REFERENCE`) spraying an ultra-fine weightless cloud of pure Damascus rosewater hydrosol.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom window (`@LOCATION_REFERENCE`) with warm morning rays. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait profile at face height, 24fps, crisp backlit mist droplets.

### F. Lighting
Warm 4600K morning window sunbeams backlighting microscopic floating mist droplets.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm profile as `@PERSON_REFERENCE` raises `@PRODUCT_REFERENCE` smoothly at arm's length and closes her eyes calmly.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, one crisp atomizer press releases a weightless sunlit mist cloud that settles gently over dewy skin.

### H. Audio
Crisp airy ultra-fine micro-mist pssshhh and serene quiet morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid heavy dripping garden-hose spray, garbled bottle label text, squinting grimace, or distorted fingers.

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
