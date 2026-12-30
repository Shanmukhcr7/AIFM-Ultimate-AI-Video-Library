# SE-014: The Glare-Free E-Ink Paper Tablet Morning Porch Read

Category: Smartphone and Electronics Advertisements
Subcategory: E-Readers & Digital Paper
Concept ID: SE-014
Target Audience: Readers, researchers, and knowledge workers aged 24–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In bright direct morning sunlight on a cedar balcony (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tilts an ultra-slim E-Ink tablet (`@PRODUCT_REFERENCE`) toward the sun to prove zero mirror glare, tapping the stylus gently on the bezel.

## Creative Objective

Demonstrate paper-like daylight readability that backlit LCD/OLED tablets cannot match.

## Why This Concept Works

Showing direct sunlight hitting the screen without reflections immediately solves the buyer's biggest outdoor reading pain point.

## Visual Hook

Direct morning sunlight hits the matte E-Ink surface with zero harsh glass glare while nearby foliage casts gentle leaf shadows.

## Required References

- `@PERSON_REFERENCE`: Calm reader (`@PERSON_REFERENCE`) wearing an oatmeal linen overshirt, seated comfortably outdoors.
- `@PRODUCT_REFERENCE`: Ultra-slim chalk-white bezel E-Ink digital paper tablet (`@PRODUCT_REFERENCE`) with matte aluminum back and attached magnetic stylus.
- `@LOCATION_REFERENCE`: Sun-dappled cedar wooden balcony (`@LOCATION_REFERENCE`) overlooking soft green garden foliage in crisp morning sunlight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Calm reader (`@PERSON_REFERENCE`) wearing an oatmeal linen overshirt, seated comfortably outdoors)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sun-dappled cedar wooden balcony (`@LOCATION_REFERENCE`) overlooking soft green garden foliage in crisp morning sunlight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-slim chalk-white bezel E-Ink digital paper tablet (`@PRODUCT_REFERENCE`) with matte aluminum back and attached magnetic stylus)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Over-the-shoulder 50mm shot as `@PERSON_REFERENCE` tilts `@PRODUCT_REFERENCE` slightly into direct morning sunbeams, showing a completely matte, glare-free surface.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests the magnetic stylus cleanly onto the side rail of `@PRODUCT_REFERENCE` and leans back calmly into the morning light.

## Main Production Prompt

### A. Video Objective
Demonstrate paper-like daylight readability that backlit LCD/OLED tablets cannot match.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Calm reader (`@PERSON_REFERENCE`) wearing an oatmeal linen overshirt, seated comfortably outdoors interacting naturally with Ultra-slim chalk-white bezel E-Ink digital paper tablet (`@PRODUCT_REFERENCE`) with matte aluminum back and attached magnetic stylus.

### D. Environment, Physical Geography & Prop Continuity
Sun-dappled cedar wooden balcony (`@LOCATION_REFERENCE`) overlooking soft green garden foliage in crisp morning sunlight. Fixed spatial positions throughout.

### E. Cinematography
50mm handheld-stabilized cinema lens at 24fps, gentle shoulder-level framing.

### F. Lighting
Bright natural morning sunbeams (5200K) dappled through tree leaves + warm wooden deck bounce fill.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Over-the-shoulder 50mm shot as `@PERSON_REFERENCE` tilts `@PRODUCT_REFERENCE` slightly into direct morning sunbeams, showing a completely matte, glare-free surface.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests the magnetic stylus cleanly onto the side rail of `@PRODUCT_REFERENCE` and leans back calmly into the morning light.

### H. Audio
Gentle morning breeze through leaves, distant soft birdsong, and crisp magnetic stylus click. No music, no voiceover.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid glossy mirror screen glare, garbled tiny page text, extra fingers, warped tablet bezel, or flickering leaf shadows.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
