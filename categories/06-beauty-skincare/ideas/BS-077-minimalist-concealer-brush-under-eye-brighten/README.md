# BS-077: The Paw-Shaped Concealer Brush Under-Eye Tap

Category: Beauty and Skincare Advertisements
Subcategory: Complexion & Concealers
Concept ID: BS-077
Target Audience: Everyday makeup buyers aged 18–48
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In bright crisp daylight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps one tiny dot of lightweight serum concealer gently into her inner under-eye using a slanted fingertip-shaped brush (`@PRODUCT_REFERENCE`) for instant rested brightness.

## Creative Objective

Show crease-free minimal-product concealer placement.

## Why This Concept Works

One-dot inner-corner brightening with a 'kitten-paw' brush is a massive viral makeup technique.

## Visual Hook

A slanted fingertip-shaped concealer brush melts one tiny dot of serum concealer invisibly into the inner under-eye shadow.

## Required References

- `@PERSON_REFERENCE`: Model's upper face (`@PERSON_REFERENCE`) with natural under-eye skin texture.
- `@PRODUCT_REFERENCE`: Slanted kitten-paw-shaped dense soft concealer brush (`@PRODUCT_REFERENCE`) tapping sheer serum concealer smoothly into the inner under-eye corner.
- `@LOCATION_REFERENCE`: Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model's upper face (`@PERSON_REFERENCE`) with natural under-eye skin texture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slanted kitten-paw-shaped dense soft concealer brush (`@PRODUCT_REFERENCE`) tapping sheer serum concealer smoothly into the inner under-eye corner)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up showing one tiny dot of serum concealer at the inner under-eye corner beside `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps gently with the slanted brush tip, brightening the shadow seamlessly with zero creasing.

## Main Production Prompt

### A. Video Objective
Show crease-free minimal-product concealer placement.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model's upper face (`@PERSON_REFERENCE`) with natural under-eye skin texture applying/demonstrating Slanted kitten-paw-shaped dense soft concealer brush (`@PRODUCT_REFERENCE`) tapping sheer serum concealer smoothly into the inner under-eye corner.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit studio vanity mirror (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm portrait macro locked on the under-eye inner corner, 24fps.

### F. Lighting
Bright crisp morning daylight (5200K) preserving realistic under-eye skin texture.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up showing one tiny dot of serum concealer at the inner under-eye corner beside `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps gently with the slanted brush tip, brightening the shadow seamlessly with zero creasing.

### H. Audio
Soft delicate brush tap and quiet morning studio stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thick cakey white triangle mask, dry cracked creases, extra brushes, or blurred skin filter.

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
