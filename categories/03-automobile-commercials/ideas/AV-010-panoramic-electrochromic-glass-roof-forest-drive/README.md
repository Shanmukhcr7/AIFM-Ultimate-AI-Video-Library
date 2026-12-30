# AV-010: The Electrochromic Glass Roof Redwood Canopy Tint

Category: Automobile and Vehicle Commercials
Subcategory: Cabin Tech & Luxury SUVs
Concept ID: AV-010
Target Audience: Luxury SUV buyers and road-trip families aged 28–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising calmly beneath towering sunlit redwoods (`@LOCATION_REFERENCE`), a seamless panoramic electrochromic glass roof (`@PRODUCT_REFERENCE`) transitions smoothly from crystal-clear sky view to a soft frosted shade wave.

## Creative Objective

Showcase futuristic cabin glass comfort without mechanical cloth sunshades.

## Why This Concept Works

Point-of-view canopy framing paired with a smooth electrochromic tint wave feels unmistakably next-gen luxury.

## Visual Hook

Looking straight up through a seamless panoramic cabin roof as towering redwood trees glide past—then frosted electrochromic glass shifts smoothly to cool shade.

## Required References

- `@PRODUCT_REFERENCE`: Expansive edge-to-edge panoramic electrochromic glass roof (`@PRODUCT_REFERENCE`) inside a minimalist cream-leather luxury SUV cabin.
- `@LOCATION_REFERENCE`: Towering sunlit California redwood forest highway (`@LOCATION_REFERENCE`) streaming smoothly overhead.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/vehicle-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Towering sunlit California redwood forest highway (`@LOCATION_REFERENCE`) streaming smoothly overhead)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Expansive edge-to-edge panoramic electrochromic glass roof (`@PRODUCT_REFERENCE`) inside a minimalist cream-leather luxury SUV cabin)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Upward 24mm POV through the crystal-clear panoramic glass of `@PRODUCT_REFERENCE` as towering redwood crowns glide smoothly overhead.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a clean segmented frosted tint wave sweeps smoothly front-to-back across `@PRODUCT_REFERENCE`, diffusing harsh sun glare.

## Main Production Prompt

### A. Video Objective
Showcase futuristic cabin glass comfort without mechanical cloth sunshades.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Expansive edge-to-edge panoramic electrochromic glass roof (`@PRODUCT_REFERENCE`) inside a minimalist cream-leather luxury SUV cabin.

### D. Environment, Physical Geography & Prop Continuity
Towering sunlit California redwood forest highway (`@LOCATION_REFERENCE`) streaming smoothly overhead. Fixed spatial positions throughout.

### E. Cinematography
24mm wide interior upward-facing cinema lens mounted on center console, 24fps.

### F. Lighting
Dappled golden forest sunbeams (4600K) streaming through tall redwoods, softening cleanly as glass tints.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Upward 24mm POV through the crystal-clear panoramic glass of `@PRODUCT_REFERENCE` as towering redwood crowns glide smoothly overhead.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a clean segmented frosted tint wave sweeps smoothly front-to-back across `@PRODUCT_REFERENCE`, diffusing harsh sun glare.

### H. Audio
Whisper-quiet cabin highway glide and gentle muted forest wind rush outside acoustic glass. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked roof pillars, flickering tree trunks, garbled overhead console buttons, or shattered glass artifacts.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
