# SE-030: The Palm-Sized Anodized Mini PC Minimalist Studio Desk

Category: Smartphone and Electronics Advertisements
Subcategory: Compact Computing
Concept ID: SE-030
Target Audience: Minimalist desk builders, developers, and home-studio creators aged 22–50
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a clean matte-oak desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sets a palm-sized anodized aluminum Mini PC (`@PRODUCT_REFERENCE`) gently into place beside the monitor stand and presses the rear power button, lighting a tiny pin LED.

## Creative Objective

Show extreme power-to-size efficiency and clutter-free desk aesthetics.

## Why This Concept Works

Human hand scale next to a precision aluminum cube communicates compactness faster than any millimeter spec sheet.

## Visual Hook

A human hand enters frame next to the tiny aluminum cube—immediately revealing its surprisingly compact desktop footprint.

## Required References

- `@PERSON_REFERENCE`: Designer's hand (`@PERSON_REFERENCE`) wearing a clean slate-blue Oxford shirt cuff.
- `@PRODUCT_REFERENCE`: Palm-sized square bead-blasted silver anodized aluminum Mini PC (`@PRODUCT_REFERENCE`) with precision radius corners and single subtle warm-white pin LED.
- `@LOCATION_REFERENCE`: Clean matte-oak architectural studio desk (`@LOCATION_REFERENCE`) beside a ceramic mug and minimal monitor stand leg.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Designer's hand (`@PERSON_REFERENCE`) wearing a clean slate-blue Oxford shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean matte-oak architectural studio desk (`@LOCATION_REFERENCE`) beside a ceramic mug and minimal monitor stand leg)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Palm-sized square bead-blasted silver anodized aluminum Mini PC (`@PRODUCT_REFERENCE`) with precision radius corners and single subtle warm-white pin LED)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm tabletop slider push as `@PERSON_REFERENCE` lowers `@PRODUCT_REFERENCE` gently onto the matte-oak desk with clean spatial precision.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the rear edge cleanly, illuminating the single tiny warm-white pin LED as the hand withdraws smoothly from frame.

## Main Production Prompt

### A. Video Objective
Show extreme power-to-size efficiency and clutter-free desk aesthetics.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Designer's hand (`@PERSON_REFERENCE`) wearing a clean slate-blue Oxford shirt cuff interacting naturally with Palm-sized square bead-blasted silver anodized aluminum Mini PC (`@PRODUCT_REFERENCE`) with precision radius corners and single subtle warm-white pin LED.

### D. Environment, Physical Geography & Prop Continuity
Clean matte-oak architectural studio desk (`@LOCATION_REFERENCE`) beside a ceramic mug and minimal monitor stand leg. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on smooth tabletop slider, 24fps, clean three-quarter framing.

### F. Lighting
Soft neutral studio window light (5200K) creating silky bead-blasted aluminum reflections.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm tabletop slider push as `@PERSON_REFERENCE` lowers `@PRODUCT_REFERENCE` gently onto the matte-oak desk with clean spatial precision.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` taps the rear edge cleanly, illuminating the single tiny warm-white pin LED as the hand withdraws smoothly from frame.

### H. Audio
Soft rubber-foot placement thud on oak wood, crisp tactile power click, and near-silent studio room tone. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid oversized proportions, multiple blinking LEDs, garbled front ports, or floating unit.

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
