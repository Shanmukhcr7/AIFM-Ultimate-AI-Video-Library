# AV-019: The Electric Truck Front-Trunk Campsite Kettle Power

Category: Automobile and Vehicle Commercials
Subcategory: Electric Trucks & Utility
Concept ID: AV-019
Target Audience: Weekend campers, tailgaters, and EV truck buyers aged 26–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a misty lakeside campsite (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts the front power-frunk of a matte-granite electric truck (`@PRODUCT_REFERENCE`), plugs a compact electric kettle into the recessed AC outlet, and pours hot water into an enamel mug.

## Creative Objective

Highlight practical off-grid onboard power and flat-floor frunk utility.

## Why This Concept Works

Seeing a silent truck front trunk power morning coffee in the woods turns an EV spec into a vivid weekend story.

## Visual Hook

Where an engine used to sit, an electric truck's front trunk opens into a clean powered camp kitchen counter boiling morning coffee.

## Required References

- `@PERSON_REFERENCE`: Camper (`@PERSON_REFERENCE`) wearing a warm flannel overshirt over a charcoal thermal tee.
- `@PRODUCT_REFERENCE`: Matte-granite electric pickup truck front power-frunk (`@PRODUCT_REFERENCE`) open to reveal a flat rubberized cargo floor, recessed AC power outlets, and compact matte electric kettle.
- `@LOCATION_REFERENCE`: Misty pine-lake forest campsite at cool blue-gold sunrise (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Camper (`@PERSON_REFERENCE`) wearing a warm flannel overshirt over a charcoal thermal tee)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty pine-lake forest campsite at cool blue-gold sunrise (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-granite electric pickup truck front power-frunk (`@PRODUCT_REFERENCE`) open to reveal a flat rubberized cargo floor, recessed AC power outlets, and compact matte electric kettle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` stands before the open front trunk of `@PRODUCT_REFERENCE` and plugs the kettle cord cleanly into the recessed AC outlet.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the kettle gently and pours steaming water into an enamel camp mug resting on the flat frunk bumper lip.

## Main Production Prompt

### A. Video Objective
Highlight practical off-grid onboard power and flat-floor frunk utility.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Camper (`@PERSON_REFERENCE`) wearing a warm flannel overshirt over a charcoal thermal tee interacting naturally with Matte-granite electric pickup truck front power-frunk (`@PRODUCT_REFERENCE`) open to reveal a flat rubberized cargo floor, recessed AC power outlets, and compact matte electric kettle.

### D. Environment, Physical Geography & Prop Continuity
Misty pine-lake forest campsite at cool blue-gold sunrise (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens at grille-height three-quarter angle, 24fps.

### F. Lighting
Cool misty pine morning light (5800K) warmed by recessed frunk LED strip illumination.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` stands before the open front trunk of `@PRODUCT_REFERENCE` and plugs the kettle cord cleanly into the recessed AC outlet.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lifts the kettle gently and pours steaming water into an enamel camp mug resting on the flat frunk bumper lip.

### H. Audio
Crisp outlet plug click, gentle kettle simmer, steaming water pour, and peaceful misty forest birdsong. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid combustion engine parts inside frunk, floating kettle, garbled outlet labels, or distorted hands.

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
- **Duration:** 15 seconds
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
