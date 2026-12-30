# BS-054: The Rose-Terracotta Multi-Use Lip & Cheek Balm Pot

Category: Beauty and Skincare Advertisements
Subcategory: Minimalist Multi-Use Makeup
Concept ID: BS-054
Target Audience: Capsule-makeup travelers and clean-beauty buyers aged 18–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit café table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` warms a touch of creamy rose-terracotta multi-use balm (`@PRODUCT_REFERENCE`) on her ring finger, taps it onto her cheek, and presses the remainder cleanly onto her lips.

## Creative Objective

Show minimalist one-pot monochrome makeup harmony for travel bags.

## Why This Concept Works

One-pot lip-and-cheek monochromatic looks appeal hugely to capsule-beauty shoppers.

## Visual Hook

One single fingertip pot—tapped onto cheeks and swiped across lips for effortless monochromatic warmth in ten seconds.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with fresh natural skin wearing a clean cream knit top.
- `@PRODUCT_REFERENCE`: Minimalist matte-stoneware pot holding creamy rose-terracotta multi-use lip-and-cheek balm (`@PRODUCT_REFERENCE`) dabbed seamlessly onto both cheek and lips.
- `@LOCATION_REFERENCE`: Sunlit Parisian café terrace table (`@LOCATION_REFERENCE`) in soft morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with fresh natural skin wearing a clean cream knit top)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Parisian café terrace table (`@LOCATION_REFERENCE`) in soft morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist matte-stoneware pot holding creamy rose-terracotta multi-use lip-and-cheek balm (`@PRODUCT_REFERENCE`) dabbed seamlessly onto both cheek and lips)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` taps creamy rose-terracotta balm (`@PRODUCT_REFERENCE`) gently into her sunlit cheek.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses the matching soft tint cleanly across her lower lip, smiling naturally.

## Main Production Prompt

### A. Video Objective
Show minimalist one-pot monochrome makeup harmony for travel bags.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with fresh natural skin wearing a clean cream knit top applying/demonstrating Minimalist matte-stoneware pot holding creamy rose-terracotta multi-use lip-and-cheek balm (`@PRODUCT_REFERENCE`) dabbed seamlessly onto both cheek and lips.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Parisian café terrace table (`@LOCATION_REFERENCE`) in soft morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro shifting naturally from cheek tap to lip press, 24fps.

### F. Lighting
Warm crisp morning café daylight (4800K) illuminating natural cohesive rose-terracotta flush.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` taps creamy rose-terracotta balm (`@PRODUCT_REFERENCE`) gently into her sunlit cheek.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses the matching soft tint cleanly across her lower lip, smiling naturally.

### H. Audio
Subtle gentle fingertip pat and quiet morning café stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh mismatched clown blush, garbled pot lid logos, extra fingers, or blurred skin filter.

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
