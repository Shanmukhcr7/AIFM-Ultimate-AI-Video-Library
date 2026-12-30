# LB-074: The Hand-Rolled Silk Pocket Square Presidential Fold

Category: Luxury Brand Commercials
Subcategory: Sartorial Menswear & Craft
Concept ID: LB-074
Target Audience: Tailoring connoisseurs and formalwear buyers aged 26–62
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in crisp morning light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` folds a hand-rolled slate-edged linen-silk pocket square (`@PRODUCT_REFERENCE`) cleanly flat and slips it into a charcoal blazer breast pocket with surgical precision.

## Creative Objective

Show hand-rolled edge stitching and classic sartorial restraint.

## Why This Concept Works

A crisp TV/Presidential pocket-square tuck is timeless tailored elegance in 8 seconds.

## Visual Hook

Fingertips slide a hand-rolled slate-bordered pocket square into a charcoal breast welt—leaving a razor-clean quarter-inch trim.

## Required References

- `@PERSON_REFERENCE`: Gentleman's fingers (`@PERSON_REFERENCE`) wearing a crisp white shirt cuff.
- `@PRODUCT_REFERENCE`: Crisp ivory-and-slate contrast hand-rolled Italian linen-silk pocket square (`@PRODUCT_REFERENCE`) tucked neatly into a charcoal worsted blazer welt pocket.
- `@LOCATION_REFERENCE`: Sunlit heritage tailoring dressing area (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gentleman's fingers (`@PERSON_REFERENCE`) wearing a crisp white shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit heritage tailoring dressing area (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp ivory-and-slate contrast hand-rolled Italian linen-silk pocket square (`@PRODUCT_REFERENCE`) tucked neatly into a charcoal worsted blazer welt pocket)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns the folded crisp slate-edged top of `@PRODUCT_REFERENCE` above the charcoal breast welt.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides `@PRODUCT_REFERENCE` smoothly down until just a clean quarter-inch horizontal trim peeks cleanly out.

## Main Production Prompt

### A. Video Objective
Show hand-rolled edge stitching and classic sartorial restraint.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Gentleman's fingers (`@PERSON_REFERENCE`) wearing a crisp white shirt cuff interacting gracefully with Crisp ivory-and-slate contrast hand-rolled Italian linen-silk pocket square (`@PRODUCT_REFERENCE`) tucked neatly into a charcoal worsted blazer welt pocket.

### D. Environment, Physical Geography & Prop Continuity
Sunlit heritage tailoring dressing area (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at breast-pocket height, 24fps.

### F. Lighting
Warm crisp morning window light (4900K) catching hand-rolled edge stitches and fine worsted wool.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns the folded crisp slate-edged top of `@PRODUCT_REFERENCE` above the charcoal breast welt.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides `@PRODUCT_REFERENCE` smoothly down until just a clean quarter-inch horizontal trim peeks cleanly out.

### H. Audio
Soft fine linen-silk brush against worsted wool and quiet morning dressing-room stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid messy puffy clown handkerchief, shiny polyester square, extra pockets, or distorted fingers.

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
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
