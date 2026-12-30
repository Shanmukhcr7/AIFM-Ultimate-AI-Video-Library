# BS-011: The Glossy Berry-Sheer Lip Oil Cushion Applicator

Category: Beauty and Skincare Advertisements
Subcategory: Lip Care & Color
Concept ID: BS-011
Target Audience: Gen-Z & millennial beauty buyers aged 16–38
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In crisp sunlit studio light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides a plush doe-foot wand dipped in translucent sheer-berry botanical lip oil (`@PRODUCT_REFERENCE`) smoothly across her lower lip, leaving mirror-glass hydration.

## Creative Objective

Showcase non-sticky glass-like lip oil cushion shine and plush wand comfort.

## Why This Concept Works

Close-up lip-oil doe-foot glides consistently achieve massive replay rates on beauty TikTok.

## Visual Hook

Extreme macro of a plush oversized doe-foot wand painting mirror-glass sheer berry shine effortlessly across natural lips.

## Required References

- `@PERSON_REFERENCE`: Model's lower face (`@PERSON_REFERENCE`) with natural hydrated skin texture.
- `@PRODUCT_REFERENCE`: Plush oversized doe-foot wand (`@PRODUCT_REFERENCE`) gliding translucent sheer-berry botanical lip oil smoothly across natural lips for glass-like non-sticky shine.
- `@LOCATION_REFERENCE`: Sunlit clean studio vanity mirror (`@LOCATION_REFERENCE`) in crisp afternoon daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model's lower face (`@PERSON_REFERENCE`) with natural hydrated skin texture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit clean studio vanity mirror (`@LOCATION_REFERENCE`) in crisp afternoon daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Plush oversized doe-foot wand (`@PRODUCT_REFERENCE`) gliding translucent sheer-berry botanical lip oil smoothly across natural lips for glass-like non-sticky shine)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm macro as `@PERSON_REFERENCE` touches the plush berry-tinted wand of `@PRODUCT_REFERENCE` gently onto her lower lip.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wand sweeps smoothly side-to-side leaving a luminous mirror-glass sheer berry finish.

## Main Production Prompt

### A. Video Objective
Showcase non-sticky glass-like lip oil cushion shine and plush wand comfort.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model's lower face (`@PERSON_REFERENCE`) with natural hydrated skin texture applying/demonstrating Plush oversized doe-foot wand (`@PRODUCT_REFERENCE`) gliding translucent sheer-berry botanical lip oil smoothly across natural lips for glass-like non-sticky shine.

### D. Environment, Physical Geography & Prop Continuity
Sunlit clean studio vanity mirror (`@LOCATION_REFERENCE`) in crisp afternoon daylight. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked tightly on lips and wand tip, 24fps.

### F. Lighting
Crisp natural window key light (5000K) creating clean liquid specular shine across lips.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm macro as `@PERSON_REFERENCE` touches the plush berry-tinted wand of `@PRODUCT_REFERENCE` gently onto her lower lip.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wand sweeps smoothly side-to-side leaving a luminous mirror-glass sheer berry finish.

### H. Audio
Subtle gentle wand pop-out whisper and serene studio stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid sticky stringy glue strands, garbled wand lettering, overdrawn messy lipstick, or distorted teeth.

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
