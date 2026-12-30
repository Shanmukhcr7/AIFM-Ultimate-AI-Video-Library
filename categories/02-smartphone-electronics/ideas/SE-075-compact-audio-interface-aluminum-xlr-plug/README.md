# SE-075: The Anodized Desktop Audio Interface XLR Click

Category: Smartphone and Electronics Advertisements
Subcategory: Creator Audio & Music Tech
Concept ID: SE-075
Target Audience: Podcasters, vocalists, and bedroom producers aged 18–45
Recommended Platform: YouTube Shorts / TikTok / Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On an oak home-studio desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` seats a braided XLR microphone cable cleanly into a compact gunmetal audio interface (`@PRODUCT_REFERENCE`) and turns the knurled gain dial gently.

## Creative Objective

Communicate studio-grade hardware tactility in a compact desktop footprint.

## Why This Concept Works

The crisp click of a locking XLR plug followed by a smooth gain turn is pure creator ASMR.

## Visual Hook

Fingertips push a heavy braided XLR connector cleanly into a machined gunmetal audio interface until the silver latch clicks.

## Required References

- `@PERSON_REFERENCE`: Producer's hand (`@PERSON_REFERENCE`) wearing a clean black knit crewneck cuff.
- `@PRODUCT_REFERENCE`: Compact sloped gunmetal-aluminum 2-channel USB-C audio interface (`@PRODUCT_REFERENCE`) with knurled metallic gain knob and Neutrik-style combo XLR jack.
- `@LOCATION_REFERENCE`: Minimalist oak home-studio desk (`@LOCATION_REFERENCE`) lit by warm studio lamp and soft afternoon window shadow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Producer's hand (`@PERSON_REFERENCE`) wearing a clean black knit crewneck cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist oak home-studio desk (`@LOCATION_REFERENCE`) lit by warm studio lamp and soft afternoon window shadow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact sloped gunmetal-aluminum 2-channel USB-C audio interface (`@PRODUCT_REFERENCE`) with knurled metallic gain knob and Neutrik-style combo XLR jack)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns and pushes the XLR plug smoothly into the front combo jack of `@PRODUCT_REFERENCE` until it clicks locked.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns the knurled aluminum gain knob smoothly clockwise as a subtle warm-white halo lights cleanly.

## Main Production Prompt

### A. Video Objective
Communicate studio-grade hardware tactility in a compact desktop footprint.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Producer's hand (`@PERSON_REFERENCE`) wearing a clean black knit crewneck cuff interacting naturally with Compact sloped gunmetal-aluminum 2-channel USB-C audio interface (`@PRODUCT_REFERENCE`) with knurled metallic gain knob and Neutrik-style combo XLR jack.

### D. Environment, Physical Geography & Prop Continuity
Minimalist oak home-studio desk (`@LOCATION_REFERENCE`) lit by warm studio lamp and soft afternoon window shadow. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime on tabletop slider, 24fps, crisp metallic detail.

### F. Lighting
Warm 3600K studio desk lamp + cool window fill tracing machined gunmetal bevels.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns and pushes the XLR plug smoothly into the front combo jack of `@PRODUCT_REFERENCE` until it clicks locked.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns the knurled aluminum gain knob smoothly clockwise as a subtle warm-white halo lights cleanly.

### H. Audio
Crisp locking XLR latch click, smooth damped gain pot turn, and quiet studio room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid extra XLR sockets, crooked gain knob, garbled LED meter text, or distorted fingers.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
