# LB-054: The 600-Thread Sateen Ivory Bedding Morning Breeze

Category: Luxury Brand Commercials
Subcategory: Luxury Home Textiles
Concept ID: LB-054
Target Audience: Luxury homebuyers and boutique hotel connoisseurs aged 26–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit limestone bedroom (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides their palm gently across lustrous ivory Egyptian cotton sateen bedding (`@PRODUCT_REFERENCE`) while sheer window curtains billow softly in morning breeze.

## Creative Objective

Make luminous long-staple cotton sateen coolness and quiet hotel serenity tangible.

## Why This Concept Works

Soft morning wind over piped ivory bedding in sunlit stone bedrooms is timeless hospitality luxury.

## Visual Hook

Morning sea breeze sweeps across crisp champagne-piped Egyptian cotton sateen as a hand smooths pillow-soft folds.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with relaxed morning movement.
- `@PRODUCT_REFERENCE`: Lustrous long-staple Egyptian cotton sateen ivory duvet and pillow shams (`@PRODUCT_REFERENCE`) with subtle tonal champagne cord piping.
- `@LOCATION_REFERENCE`: Sunlit minimalist Mediterranean limestone bedroom (`@LOCATION_REFERENCE`) with sheer linen curtains billowing softly.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with relaxed morning movement)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist Mediterranean limestone bedroom (`@LOCATION_REFERENCE`) with sheer linen curtains billowing softly)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Lustrous long-staple Egyptian cotton sateen ivory duvet and pillow shams (`@PRODUCT_REFERENCE`) with subtle tonal champagne cord piping)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm slider glide across the luminous champagne-piped pillow shams of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths their palm lightly across the cool ivory sateen sheet as sheer curtains sway gently.

## Main Production Prompt

### A. Video Objective
Make luminous long-staple cotton sateen coolness and quiet hotel serenity tangible.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with relaxed morning movement interacting gracefully with Lustrous long-staple Egyptian cotton sateen ivory duvet and pillow shams (`@PRODUCT_REFERENCE`) with subtle tonal champagne cord piping.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist Mediterranean limestone bedroom (`@LOCATION_REFERENCE`) with sheer linen curtains billowing softly. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema slider gliding gently across the bed corner toward the sunlit window, 24fps.

### F. Lighting
Warm 4700K morning sunlight streaming softly through billowing sheer curtains.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm slider glide across the luminous champagne-piped pillow shams of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths their palm lightly across the cool ivory sateen sheet as sheer curtains sway gently.

### H. Audio
Soft crisp sateen cotton brush, gentle curtain breeze flutter, and peaceful morning birdsong. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny cheap satin sheets, messy tangled blankets, garbled pillow monograms, or distorted hand.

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
