# LB-009: The Hand-Polished Ebony Concert Grand Key Fallboard

Category: Luxury Brand Commercials
Subcategory: Fine Instruments & Heritage
Concept ID: LB-009
Target Audience: Musicians, collectors, and luxury home curators aged 28–65
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit private conservatory (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts the mirror-gloss ebony fallboard of a concert grand piano (`@PRODUCT_REFERENCE`) and depresses one single resonant low chord gently.

## Creative Objective

Showcase mirror-ebony lacquer depth and serene acoustic craftsmanship.

## Why This Concept Works

Watching a slow-rise mirror fallboard reflect tall morning light creates instant hush and reverence.

## Visual Hook

Fingertips lift a mirror-gloss ebony fallboard smoothly upward—revealing pristine keys reflecting tall conservatory morning windows.

## Required References

- `@PERSON_REFERENCE`: Pianist's hands (`@PERSON_REFERENCE`) wearing a clean black tailored blazer cuff.
- `@PRODUCT_REFERENCE`: Mirror-gloss hand-rubbed ebony concert grand piano (`@PRODUCT_REFERENCE`) with hydraulic slow-close key fallboard and crisp ivory-matte keys.
- `@LOCATION_REFERENCE`: Sunlit minimalist oak-and-plaster private music conservatory (`@LOCATION_REFERENCE`) with tall morning windows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pianist's hands (`@PERSON_REFERENCE`) wearing a clean black tailored blazer cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist oak-and-plaster private music conservatory (`@LOCATION_REFERENCE`) with tall morning windows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Mirror-gloss hand-rubbed ebony concert grand piano (`@PRODUCT_REFERENCE`) with hydraulic slow-close key fallboard and crisp ivory-matte keys)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm close-up as `@PERSON_REFERENCE` lifts the mirror-ebony fallboard of `@PRODUCT_REFERENCE` gently upward to reveal clean keys.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers fingertips softly onto the keys to strike one warm, lingering resonant chord.

## Main Production Prompt

### A. Video Objective
Showcase mirror-ebony lacquer depth and serene acoustic craftsmanship.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Pianist's hands (`@PERSON_REFERENCE`) wearing a clean black tailored blazer cuff interacting gracefully with Mirror-gloss hand-rubbed ebony concert grand piano (`@PRODUCT_REFERENCE`) with hydraulic slow-close key fallboard and crisp ivory-matte keys.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist oak-and-plaster private music conservatory (`@LOCATION_REFERENCE`) with tall morning windows. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens gliding gently parallel to the keyboard, 24fps.

### F. Lighting
Soft morning conservatory window light (5000K) reflecting cleanly in mirror-black ebony lacquer.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm close-up as `@PERSON_REFERENCE` lifts the mirror-ebony fallboard of `@PRODUCT_REFERENCE` gently upward to reveal clean keys.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers fingertips softly onto the keys to strike one warm, lingering resonant chord.

### H. Audio
Soft felt fallboard cushion tap followed by one single pure acoustic grand piano chord decaying naturally in warm hall reverb. No background track.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked distorted piano keys, garbled gold fallboard brand lettering, extra fingers, or plastic keyboard.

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
- **Duration:** 10 seconds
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
