# SE-032: The Sub-250g Folding Camera Drone Alpine Ridge Unfold

Category: Smartphone and Electronics Advertisements
Subcategory: Drones & Aerial Tech
Concept ID: SE-032
Target Audience: Travel filmmakers, solo vloggers, and hikers aged 20–45
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunrise alpine granite ridge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unfolds the four carbon-weave arms of a sub-250g camera drone (`@PRODUCT_REFERENCE`) and sets it gently onto flat rock ready for launch.

## Creative Objective

Show pocketable portability and rapid field deployment for solo adventure creators.

## Why This Concept Works

Watching a folded palm-sized unit snap open into an aerial cinema rig in seconds sells travel convenience immediately.

## Visual Hook

Gloved hands snap four folding rotor arms outward cleanly against glowing sunrise alpine peaks.

## Required References

- `@PERSON_REFERENCE`: Mountain filmmaker (`@PERSON_REFERENCE`) wearing a slate windbreaker and fingerless wool gloves.
- `@PRODUCT_REFERENCE`: Ultra-compact matte-grey folding camera drone (`@PRODUCT_REFERENCE`) with precision carbon-weave rotor arms and 3-axis gimbal glass dome.
- `@LOCATION_REFERENCE`: Wind-swept alpine granite ridge at sunrise (`@LOCATION_REFERENCE`) overlooking misty pine valleys below.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Mountain filmmaker (`@PERSON_REFERENCE`) wearing a slate windbreaker and fingerless wool gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Wind-swept alpine granite ridge at sunrise (`@LOCATION_REFERENCE`) overlooking misty pine valleys below)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-compact matte-grey folding camera drone (`@PRODUCT_REFERENCE`) with precision carbon-weave rotor arms and 3-axis gimbal glass dome)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium close-up as `@PERSON_REFERENCE` smoothly snaps open the front and rear folding arms of `@PRODUCT_REFERENCE` until each hinge locks cleanly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sets `@PRODUCT_REFERENCE` onto the flat granite rock as the rotors spin up gently in crisp morning rim light.

## Main Production Prompt

### A. Video Objective
Show pocketable portability and rapid field deployment for solo adventure creators.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Mountain filmmaker (`@PERSON_REFERENCE`) wearing a slate windbreaker and fingerless wool gloves interacting naturally with Ultra-compact matte-grey folding camera drone (`@PRODUCT_REFERENCE`) with precision carbon-weave rotor arms and 3-axis gimbal glass dome.

### D. Environment, Physical Geography & Prop Continuity
Wind-swept alpine granite ridge at sunrise (`@LOCATION_REFERENCE`) overlooking misty pine valleys below. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema prime at 24fps, crisp medium close-up tracking hands to flat rock.

### F. Lighting
Golden sunrise rim light (4000K) from valley horizon + cool blue alpine sky ambient fill.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium close-up as `@PERSON_REFERENCE` smoothly snaps open the front and rear folding arms of `@PRODUCT_REFERENCE` until each hinge locks cleanly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sets `@PRODUCT_REFERENCE` onto the flat granite rock as the rotors spin up gently in crisp morning rim light.

### H. Audio
Crisp carbon hinge clicks, gentle alpine wind across rock, and soft brushless rotor hum. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid extra rotor blades, bent arms, distorted gloved fingers, or floating drone.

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
