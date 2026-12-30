# BS-084: The Mulberry Silk Hair-Drying Turban Twist

Category: Beauty and Skincare Advertisements
Subcategory: Hair Protection & Bath
Concept ID: BS-084
Target Audience: Curly-hair & low-heat haircare buyers aged 18–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing before a sunlit spa mirror (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` twists the front tail of a silk-lined hair turban (`@PRODUCT_REFERENCE`) smoothly upward and secures the concealed elastic loop cleanly.

## Creative Objective

Showcase effortless one-button twist fit and frizz-reducing silk lining.

## Why This Concept Works

2-second turban twist-and-button demonstrations are evergreen curly-and-wavy haircare favorites.

## Visual Hook

Fingertips twist a silk-lined hair turban neatly upward and hook the back elastic loop—frizz-free drying with zero heat damage.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a clean waffle-cotton spa robe.
- `@PRODUCT_REFERENCE`: Lustrous champagne-oatmeal pure mulberry silk-lined hair turban towel (`@PRODUCT_REFERENCE`) with concealed elastic button loop.
- `@LOCATION_REFERENCE`: Sunlit minimalist spa bathroom mirror (`@LOCATION_REFERENCE`) in soft morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a clean waffle-cotton spa robe)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist spa bathroom mirror (`@LOCATION_REFERENCE`) in soft morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Lustrous champagne-oatmeal pure mulberry silk-lined hair turban towel (`@PRODUCT_REFERENCE`) with concealed elastic button loop)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` twists the champagne silk-lined length of `@PRODUCT_REFERENCE` smoothly upward from her forehead.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps the twist cleanly back and secures the elastic loop onto the mother-of-pearl button.

## Main Production Prompt

### A. Video Objective
Showcase effortless one-button twist fit and frizz-reducing silk lining.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a clean waffle-cotton spa robe applying/demonstrating Lustrous champagne-oatmeal pure mulberry silk-lined hair turban towel (`@PRODUCT_REFERENCE`) with concealed elastic button loop.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist spa bathroom mirror (`@LOCATION_REFERENCE`) in soft morning light. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at head-and-shoulder height, 24fps.

### F. Lighting
Warm morning bathroom window light (4900K) catching lustrous champagne silk.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` twists the champagne silk-lined length of `@PRODUCT_REFERENCE` smoothly upward from her forehead.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sweeps the twist cleanly back and secures the elastic loop onto the mother-of-pearl button.

### H. Audio
Soft silky fabric twist whisper and serene quiet morning spa stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid bulky heavy dripping bath towel falling off, extra buttons, garbled robe tags, or distorted hands.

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
