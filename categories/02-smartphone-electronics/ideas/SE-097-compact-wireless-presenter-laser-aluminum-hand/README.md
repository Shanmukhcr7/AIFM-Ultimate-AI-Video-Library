# SE-097: The Brushed-Titanium Presentation Clicker Stage Grip

Category: Smartphone and Electronics Advertisements
Subcategory: Business & Productivity Tech
Concept ID: SE-097
Target Audience: Keynote speakers, founders, and university lecturers aged 26–58
Recommended Platform: LinkedIn Video / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing calmly at the edge of a warm-lit keynote stage (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rests their thumb naturally into the concave detent of a brushed-titanium presenter remote (`@PRODUCT_REFERENCE`) and clicks smoothly forward.

## Creative Objective

Elevate executive presentation hardware from cheap black plastic to stage-worthy precision.

## Why This Concept Works

Speakers notice cheap plastic clickers immediately; sculpted titanium exudes calm executive authority.

## Visual Hook

Fingertips cradle a sculpted brushed-titanium slide clicker effortlessly in warm stage rim light before stepping toward the podium.

## Required References

- `@PERSON_REFERENCE`: Keynote speaker (`@PERSON_REFERENCE`) wearing a tailored charcoal blazer over a crisp white shirt.
- `@PRODUCT_REFERENCE`: Sleek wand-like brushed-titanium wireless presentation remote (`@PRODUCT_REFERENCE`) with single concave thumb button and concealed USB-C receiver.
- `@LOCATION_REFERENCE`: Minimalist architectural auditorium stage edge (`@LOCATION_REFERENCE`) with soft warm spotlighting and blurred dark audience seating behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Keynote speaker (`@PERSON_REFERENCE`) wearing a tailored charcoal blazer over a crisp white shirt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist architectural auditorium stage edge (`@LOCATION_REFERENCE`) with soft warm spotlighting and blurred dark audience seating behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek wand-like brushed-titanium wireless presentation remote (`@PRODUCT_REFERENCE`) with single concave thumb button and concealed USB-C receiver)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` relaxed at waist height against dark blazer wool.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE`'s thumb presses the concave titanium center button gently once before stepping smoothly forward toward center stage.

## Main Production Prompt

### A. Video Objective
Elevate executive presentation hardware from cheap black plastic to stage-worthy precision.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Keynote speaker (`@PERSON_REFERENCE`) wearing a tailored charcoal blazer over a crisp white shirt interacting naturally with Sleek wand-like brushed-titanium wireless presentation remote (`@PRODUCT_REFERENCE`) with single concave thumb button and concealed USB-C receiver.

### D. Environment, Physical Geography & Prop Continuity
Minimalist architectural auditorium stage edge (`@LOCATION_REFERENCE`) with soft warm spotlighting and blurred dark audience seating behind. Fixed spatial positions throughout.

### E. Cinematography
85mm shallow-focus cinema lens at hand-and-blazer height, 24fps.

### F. Lighting
Warm 3800K overhead stage spotlight key + cool subtle auditorium ambient rim light.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` relaxed at waist height against dark blazer wool.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE`'s thumb presses the concave titanium center button gently once before stepping smoothly forward toward center stage.

### H. Audio
Subtle damped micro-click, tailored wool sleeve rustle, and quiet vast auditorium room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap red plastic pointer buttons, garbled screen slides behind, extra buttons, or distorted fingers.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
