# BS-046: The Rosehip Sorbet Cleansing Balm Melt-to-Oil

Category: Beauty and Skincare Advertisements
Subcategory: Makeup Removers & Double Cleanse
Concept ID: BS-046
Target Audience: Everyday makeup wearers and skincare buyers aged 18–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit bathroom mirror (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` massages a pearl of pale-rosehip sorbet cleansing balm (`@PRODUCT_REFERENCE`) gently onto her cheek, watching it melt immediately into cushiony translucent oil.

## Creative Objective

Show zero-tug sorbet-to-oil melt physics.

## Why This Concept Works

Sorbet balm melting cleanly on contact is a top double-cleanse visual hook.

## Visual Hook

Fingertips smooth a sorbet-soft pale-rosehip balm onto the cheek—melting effortlessly into cushiony slip oil.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) wearing a clean ivory spa headband.
- `@PRODUCT_REFERENCE`: Silky pale-rosehip sorbet cleansing balm (`@PRODUCT_REFERENCE`) melting instantly on warm cheeks into a cushiony slip oil.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`) in soft evening/morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) wearing a clean ivory spa headband)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`) in soft evening/morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Silky pale-rosehip sorbet cleansing balm (`@PRODUCT_REFERENCE`) melting instantly on warm cheeks into a cushiony slip oil)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up showing a silky pale-rosehip sorbet dollop (`@PRODUCT_REFERENCE`) dotted onto `@PERSON_REFERENCE`'s cheek.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` massages gently in slow circles as the sorbet melts smoothly into glossy slip oil.

## Main Production Prompt

### A. Video Objective
Show zero-tug sorbet-to-oil melt physics.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) wearing a clean ivory spa headband applying/demonstrating Silky pale-rosehip sorbet cleansing balm (`@PRODUCT_REFERENCE`) melting instantly on warm cheeks into a cushiony slip oil.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom mirror (`@LOCATION_REFERENCE`) in soft evening/morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro at cheek height, 24fps.

### F. Lighting
Warm crisp window light (4900K) catching glossy melted cleansing oil sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up showing a silky pale-rosehip sorbet dollop (`@PRODUCT_REFERENCE`) dotted onto `@PERSON_REFERENCE`'s cheek.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` massages gently in slow circles as the sorbet melts smoothly into glossy slip oil.

### H. Audio
Soft gentle fingertip-on-cheek massage and quiet bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid gritty sandy paste, dripping messy puddles, extra hands, or blurred skin filter.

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
