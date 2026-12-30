# BS-030: The Hand-Tied Squirrel-Soft Powder Brush Tap

Category: Beauty and Skincare Advertisements
Subcategory: Artisanal Makeup Brushes
Concept ID: BS-030
Target Audience: Pro makeup artists and luxury brush collectors aged 22–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit studio marble station (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` swirls a cloud-soft hand-tied powder brush (`@PRODUCT_REFERENCE`) lightly across warm terracotta bronzer and taps the walnut handle once to release excess.

## Creative Objective

Show velvety uncut-bristle softness and Japanese Kumano-style brush craft.

## Why This Concept Works

Macro bristle-swirl + gentle excess tap communicates plush density immediately.

## Visual Hook

Extreme macro of cloud-soft uncut brush bristles dipping into pressed silk bronzer and tapping gently on a marble edge.

## Required References

- `@PERSON_REFERENCE`: Makeup artist's hand (`@PERSON_REFERENCE`) wearing a clean black knit cuff.
- `@PRODUCT_REFERENCE`: Japanese Kumano-inspired hand-tied uncut ultra-soft vegan goat-hair powder brush (`@PRODUCT_REFERENCE`) with lacquered walnut handle and brushed-brass ferrule.
- `@LOCATION_REFERENCE`: Sunlit minimalist makeup studio marble station (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Makeup artist's hand (`@PERSON_REFERENCE`) wearing a clean black knit cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist makeup studio marble station (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Japanese Kumano-inspired hand-tied uncut ultra-soft vegan goat-hair powder brush (`@PRODUCT_REFERENCE`) with lacquered walnut handle and brushed-brass ferrule)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` swirls the plush dome of `@PRODUCT_REFERENCE` softly over warm bronzer.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the brass ferrule lightly once above the marble edge as a tiny whisper of powder disperses.

## Main Production Prompt

### A. Video Objective
Show velvety uncut-bristle softness and Japanese Kumano-style brush craft.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Makeup artist's hand (`@PERSON_REFERENCE`) wearing a clean black knit cuff applying/demonstrating Japanese Kumano-inspired hand-tied uncut ultra-soft vegan goat-hair powder brush (`@PRODUCT_REFERENCE`) with lacquered walnut handle and brushed-brass ferrule.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist makeup studio marble station (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at compact height, 24fps.

### F. Lighting
Soft morning studio window light (5000K) catching velvety bristle tips and warm terracotta powder.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` swirls the plush dome of `@PRODUCT_REFERENCE` softly over warm bronzer.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the brass ferrule lightly once above the marble edge as a tiny whisper of powder disperses.

### H. Audio
Soft plush bristle swirl whisper, delicate wooden handle tap, and quiet studio room tone. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff spiky plastic bristles, giant smoky dust explosion, garbled pan logos, or distorted fingers.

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
