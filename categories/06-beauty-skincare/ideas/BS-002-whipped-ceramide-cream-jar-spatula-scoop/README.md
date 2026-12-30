# BS-002: The Whipped Ceramide Barrier Cream Ceramic Scoop

Category: Beauty and Skincare Advertisements
Subcategory: Moisturizers & Barrier Repair
Concept ID: BS-002
Target Audience: Dry-skin & sensitive-barrier skincare buyers aged 20–52
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit limestone shelf (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides a miniature brushed-steel spatula smoothly through a ceramic jar of whipped ceramide barrier cream (`@PRODUCT_REFERENCE`), lifting one silky cushion peak.

## Creative Objective

Make rich whipped barrier texture look irresistibly cushiony and non-greasy.

## Why This Concept Works

Cream-scooping texture ASMR is one of the highest-converting skincare visuals on TikTok.

## Visual Hook

A miniature brushed-steel spatula scoops cleanly through cloud-whipped ivory barrier cream—leaving silky peaks.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with natural skin texture and clean cream cotton sleeve cuff.
- `@PRODUCT_REFERENCE`: Heavy matte-alabaster ceramic skincare jar (`@PRODUCT_REFERENCE`) filled with cloud-soft whipped ivory ceramide barrier cream and miniature brushed-steel spatula.
- `@LOCATION_REFERENCE`: Sunlit pale limestone bathroom shelf (`@LOCATION_REFERENCE`) beside a folded waffle towel.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with natural skin texture and clean cream cotton sleeve cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pale limestone bathroom shelf (`@LOCATION_REFERENCE`) beside a folded waffle towel)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavy matte-alabaster ceramic skincare jar (`@PRODUCT_REFERENCE`) filled with cloud-soft whipped ivory ceramide barrier cream and miniature brushed-steel spatula)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` dips the slender steel spatula cleanly into the whipped ivory surface of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts one smooth silky peak of barrier cream cleanly onto the spatula tip.

## Main Production Prompt

### A. Video Objective
Make rich whipped barrier texture look irresistibly cushiony and non-greasy.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with natural skin texture and clean cream cotton sleeve cuff applying/demonstrating Heavy matte-alabaster ceramic skincare jar (`@PRODUCT_REFERENCE`) filled with cloud-soft whipped ivory ceramide barrier cream and miniature brushed-steel spatula.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pale limestone bathroom shelf (`@LOCATION_REFERENCE`) beside a folded waffle towel. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled 45 degrees above the open ceramic jar, 24fps.

### F. Lighting
Soft morning window side-light (5000K) sculpting silky whipped cream peaks.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` dips the slender steel spatula cleanly into the whipped ivory surface of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts one smooth silky peak of barrier cream cleanly onto the spatula tip.

### H. Audio
Whisper-soft creamy swirl sound and serene morning room stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid watery runny liquid, garbled jar label text, plastic cheap jar, or distorted fingers.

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
