# AV-052: The Faceted Crystal Gear Selector Night Cabin Turn

Category: Automobile and Vehicle Commercials
Subcategory: Luxury Interior & Tactile Tech
Concept ID: AV-052
Target Audience: Luxury SUV & grand-tourer buyers aged 30–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a twilight luxury cabin (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rests fingertips lightly onto a faceted crystal rotary gear selector (`@PRODUCT_REFERENCE`) and turns it smoothly clockwise with a crisp metallic detent.

## Creative Objective

Elevate everyday gear selection into fine watchmaking and crystal craft.

## Why This Concept Works

Crystal refraction under warm evening ambient glow creates instant tactile desirability.

## Visual Hook

Fingertips rotate a hand-cut faceted crystal dial glowing warmly from within—delivering jewel-like mechanical detents in twilight.

## Required References

- `@PERSON_REFERENCE`: Driver's hand (`@PERSON_REFERENCE`) wearing a tailored charcoal cashmere cuff.
- `@PRODUCT_REFERENCE`: Hand-cut faceted crystal rotary drive selector (`@PRODUCT_REFERENCE`) recessed into a matte open-pore ash center console with subtle warm-amber underglow.
- `@LOCATION_REFERENCE`: Quiet luxury sedan cabin at twilight dusk (`@LOCATION_REFERENCE`) looking toward soft blurred city streetlamps outside.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver's hand (`@PERSON_REFERENCE`) wearing a tailored charcoal cashmere cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet luxury sedan cabin at twilight dusk (`@LOCATION_REFERENCE`) looking toward soft blurred city streetlamps outside)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-cut faceted crystal rotary drive selector (`@PRODUCT_REFERENCE`) recessed into a matte open-pore ash center console with subtle warm-amber underglow)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro of `@PRODUCT_REFERENCE` catching soft internal warm-amber refraction against dark open-pore ash wood.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns `@PRODUCT_REFERENCE` smoothly one crisp notch clockwise and withdraws their hand cleanly.

## Main Production Prompt

### A. Video Objective
Elevate everyday gear selection into fine watchmaking and crystal craft.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver's hand (`@PERSON_REFERENCE`) wearing a tailored charcoal cashmere cuff interacting naturally with Hand-cut faceted crystal rotary drive selector (`@PRODUCT_REFERENCE`) recessed into a matte open-pore ash center console with subtle warm-amber underglow.

### D. Environment, Physical Geography & Prop Continuity
Quiet luxury sedan cabin at twilight dusk (`@LOCATION_REFERENCE`) looking toward soft blurred city streetlamps outside. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime locked above the center console, 24fps, razor-thin focus.

### F. Lighting
Cool blue twilight street ambient (6200K) balanced with warm 2900K internal crystal underglow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro of `@PRODUCT_REFERENCE` catching soft internal warm-amber refraction against dark open-pore ash wood.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns `@PRODUCT_REFERENCE` smoothly one crisp notch clockwise and withdraws their hand cleanly.

### H. Audio
Precision watch-grade damped detent click and whisper-quiet cabin stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled digital drive letters, crooked crystal facets, extra dials, or distorted fingers.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
