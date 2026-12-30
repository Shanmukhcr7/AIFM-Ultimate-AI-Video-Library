# BS-073: The Soothing Oat Cleansing Milk Silk Rinse

Category: Beauty and Skincare Advertisements
Subcategory: Sensitive Skincare
Concept ID: BS-073
Target Audience: Rosacea-prone & ultra-sensitive skin buyers aged 22–58
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit ceramic sink (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` massages silky non-foaming oat cleansing milk (`@PRODUCT_REFERENCE`) in slow gentle circles across her cheeks before rinsing cleanly.

## Creative Objective

Reassure sensitive-skin buyers with gentle non-stripping milky emulsion.

## Why This Concept Works

Calm non-foaming milk cleansing visually communicates barrier kindness immediately.

## Visual Hook

Zero stripping foam—just cool, velvety oat cleansing milk massaged softly across calm morning cheeks.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with calm fair-to-medium natural skin wearing a clean white headband.
- `@PRODUCT_REFERENCE`: Silky non-foaming ivory oat-milk facial cleanser (`@PRODUCT_REFERENCE`) massaged gently over cheeks with zero harsh surfactant bubbles.
- `@LOCATION_REFERENCE`: Sunlit serene white ceramic bathroom sink (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with calm fair-to-medium natural skin wearing a clean white headband)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit serene white ceramic bathroom sink (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Silky non-foaming ivory oat-milk facial cleanser (`@PRODUCT_REFERENCE`) massaged gently over cheeks with zero harsh surfactant bubbles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` massages silky ivory oat milk (`@PRODUCT_REFERENCE`) gently across her cheek.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear cool water splashes lightly to rinse clean, leaving calm hydrated skin.

## Main Production Prompt

### A. Video Objective
Reassure sensitive-skin buyers with gentle non-stripping milky emulsion.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with calm fair-to-medium natural skin wearing a clean white headband applying/demonstrating Silky non-foaming ivory oat-milk facial cleanser (`@PRODUCT_REFERENCE`) massaged gently over cheeks with zero harsh surfactant bubbles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit serene white ceramic bathroom sink (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm portrait close-up at cheek height, 24fps.

### F. Lighting
Soft calm morning bathroom window light (5000K) grazing silky milky sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` massages silky ivory oat milk (`@PRODUCT_REFERENCE`) gently across her cheek.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear cool water splashes lightly to rinse clean, leaving calm hydrated skin.

### H. Audio
Soft gentle water splash and serene quiet morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant soapy dish-soap foam bubbles, red irritated skin, extra hands, or blurred skin filter.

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
