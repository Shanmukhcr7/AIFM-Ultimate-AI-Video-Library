# LB-072: The 22-Momme Champagne Silk Eye Mask Evening

Category: Luxury Brand Commercials
Subcategory: Luxury Sleep & Wellness
Concept ID: LB-072
Target Audience: Luxury travelers and self-care gift buyers aged 24–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Beside a softly glowing alabaster bedside lamp (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts a plush 22-momme champagne mulberry silk sleep mask (`@PRODUCT_REFERENCE`) gently from crisp white linen, showing its cloud-soft padded luster.

## Creative Objective

Sell weightless sleep comfort and luminous pure-silk gifting appeal.

## Why This Concept Works

Warm evening lamp light across padded champagne silk looks irresistibly soft and restful.

## Visual Hook

Soft evening lamp light skims plush 22-momme champagne mulberry silk resting effortlessly beside a crisp ivory pillow.

## Required References

- `@PERSON_REFERENCE`: Traveler's hand (`@PERSON_REFERENCE`) wearing a clean ivory silk cuff.
- `@PRODUCT_REFERENCE`: Plush padded 22-momme champagne-gold mulberry silk sleep mask (`@PRODUCT_REFERENCE`) resting gently atop a crisp ivory cotton pillow.
- `@LOCATION_REFERENCE`: Warm evening boutique suite bedside (`@LOCATION_REFERENCE`) with soft dim alabaster lamp glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler's hand (`@PERSON_REFERENCE`) wearing a clean ivory silk cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening boutique suite bedside (`@LOCATION_REFERENCE`) with soft dim alabaster lamp glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Plush padded 22-momme champagne-gold mulberry silk sleep mask (`@PRODUCT_REFERENCE`) resting gently atop a crisp ivory cotton pillow)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up of `@PRODUCT_REFERENCE` catching warm golden luster on crisp white linen.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` lightly by its silk-covered strap, letting the plush padded mask curve softly.

## Main Production Prompt

### A. Video Objective
Sell weightless sleep comfort and luminous pure-silk gifting appeal.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Traveler's hand (`@PERSON_REFERENCE`) wearing a clean ivory silk cuff interacting gracefully with Plush padded 22-momme champagne-gold mulberry silk sleep mask (`@PRODUCT_REFERENCE`) resting gently atop a crisp ivory cotton pillow.

### D. Environment, Physical Geography & Prop Continuity
Warm evening boutique suite bedside (`@LOCATION_REFERENCE`) with soft dim alabaster lamp glow. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at pillow height, 24fps.

### F. Lighting
Warm 2800K alabaster bedside lamp key creating liquid highlights on champagne silk.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up of `@PRODUCT_REFERENCE` catching warm golden luster on crisp white linen.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` lightly by its silk-covered strap, letting the plush padded mask curve softly.

### H. Audio
Whisper-soft pure mulberry silk brush and serene quiet nighttime suite stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny cheap polyester satin, wrinkled messy bedding, garbled brand tags, or distorted fingers.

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
