# BS-088: The Rich Ceramide & Squalane Night Cream Swirl

Category: Beauty and Skincare Advertisements
Subcategory: Rich Night Moisturizers
Concept ID: BS-088
Target Audience: Dry/mature skin buyers aged 26–62
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a warm evening vanity (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unscrews a matte-black lid off frosted dark-amber glass (`@PRODUCT_REFERENCE`) and dips one fingertip gently into the rich buttery ivory night cream.

## Creative Objective

Communicate comforting overnight lipid barrier richness.

## Why This Concept Works

Rich glossy cream swirls inside dark-amber glass feel deeply restorative before bed.

## Visual Hook

Extreme macro of warm evening light swirling across rich buttery ivory ceramide repair cream inside dark-amber glass.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) wearing a soft charcoal cashmere sleeve cuff.
- `@PRODUCT_REFERENCE`: Heavy frosted dark-amber glass jar (`@PRODUCT_REFERENCE`) filled with rich buttery ivory ceramide-and-squalane overnight repair cream.
- `@LOCATION_REFERENCE`: Warm evening travertine vanity (`@LOCATION_REFERENCE`) lit by a soft bedside lamp.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) wearing a soft charcoal cashmere sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening travertine vanity (`@LOCATION_REFERENCE`) lit by a soft bedside lamp)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy frosted dark-amber glass jar (`@PRODUCT_REFERENCE`) filled with rich buttery ivory ceramide-and-squalane overnight repair cream)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts the matte-black cap cleanly off `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, one clean fingertip dips lightly into the buttery ivory swirl leaving a silky peak.

## Main Production Prompt

### A. Video Objective
Communicate comforting overnight lipid barrier richness.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) wearing a soft charcoal cashmere sleeve cuff applying/demonstrating Heavy frosted dark-amber glass jar (`@PRODUCT_REFERENCE`) filled with rich buttery ivory ceramide-and-squalane overnight repair cream.

### D. Environment, Physical Geography & Prop Continuity
Warm evening travertine vanity (`@LOCATION_REFERENCE`) lit by a soft bedside lamp. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled 45 degrees above the open jar, 24fps.

### F. Lighting
Warm 3100K evening lamp light grazing glossy cream swirl and frosted dark-amber glass.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` lifts the matte-black cap cleanly off `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, one clean fingertip dips lightly into the buttery ivory swirl leaving a silky peak.

### H. Audio
Soft cap unscrew whisper and serene quiet evening bedroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid runny watery milk, cracked dry paste, garbled jar label text, or distorted fingers.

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
