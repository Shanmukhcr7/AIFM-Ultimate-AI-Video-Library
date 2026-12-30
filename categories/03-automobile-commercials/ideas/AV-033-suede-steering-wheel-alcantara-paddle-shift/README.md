# AV-033: The Forged Carbon Paddle Shifter & Suede Wheel Macro

Category: Automobile and Vehicle Commercials
Subcategory: Performance Cockpits
Concept ID: AV-033
Target Audience: Track-day enthusiasts and sport-sedan drivers aged 22–48
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising along a sunlit mountain canyon road (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls the right forged-carbon magnetic paddle (`@PRODUCT_REFERENCE`) cleanly toward the Alcantara steering rim.

## Creative Objective

Sell crisp magnetic-paddle shift tactility and driver-focused cockpit craft.

## Why This Concept Works

Magnetic carbon paddles give automatic transmissions mechanical theater that car enthusiasts crave.

## Visual Hook

Macro close-up of fingertips snapping a forged-carbon magnetic shift paddle—delivering an unmistakable crisp mechanical click.

## Required References

- `@PERSON_REFERENCE`: Driver's fingertips (`@PERSON_REFERENCE`) with natural skin texture and dark motorsport knit cuff.
- `@PRODUCT_REFERENCE`: Flat-bottom charcoal Alcantara steering wheel (`@PRODUCT_REFERENCE`) with red 12-o'clock centering stripe and sculpted forged-carbon magnetic shift paddles.
- `@LOCATION_REFERENCE`: Sunlit sport-coupe cockpit looking forward toward blurred sunlit mountain canyon curves (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver's fingertips (`@PERSON_REFERENCE`) with natural skin texture and dark motorsport knit cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit sport-coupe cockpit looking forward toward blurred sunlit mountain canyon curves (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Flat-bottom charcoal Alcantara steering wheel (`@PRODUCT_REFERENCE`) with red 12-o'clock centering stripe and sculpted forged-carbon magnetic shift paddles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE`'s right fingers hover lightly behind the sculpted carbon paddle of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the paddle crisply backward and releases it to snap back flush.

## Main Production Prompt

### A. Video Objective
Sell crisp magnetic-paddle shift tactility and driver-focused cockpit craft.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver's fingertips (`@PERSON_REFERENCE`) with natural skin texture and dark motorsport knit cuff interacting naturally with Flat-bottom charcoal Alcantara steering wheel (`@PRODUCT_REFERENCE`) with red 12-o'clock centering stripe and sculpted forged-carbon magnetic shift paddles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit sport-coupe cockpit looking forward toward blurred sunlit mountain canyon curves (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime mounted behind the steering column, 24fps, crisp paddle edge focus.

### F. Lighting
Warm late-afternoon canyon sunlight (4500K) grazing charcoal Alcantara nap and marbled carbon weave.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE`'s right fingers hover lightly behind the sculpted carbon paddle of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the paddle crisply backward and releases it to snap back flush.

### H. Audio
Crisp magnetic paddle snap-click over a clean rising sport exhaust downshift blip. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled digital gauge screens, extra fingers, crooked steering wheel, or plastic toy paddles.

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
