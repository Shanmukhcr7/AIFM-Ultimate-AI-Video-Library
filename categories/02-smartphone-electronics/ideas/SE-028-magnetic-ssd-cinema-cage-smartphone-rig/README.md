# SE-028: The Modular Smartphone Cinema Cage & Magnetic SSD Rig

Category: Smartphone and Electronics Advertisements
Subcategory: Mobile Filmmaking Gear
Concept ID: SE-028
Target Audience: Mobile filmmakers, indie creators, and commercial shooters aged 20–42
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit concrete studio (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` snaps a compact magnetic SSD cleanly onto the back of a machined smartphone cinema cage (`@PRODUCT_REFERENCE`) and seats the short braided right-angle cable.

## Creative Objective

Show modular pro-filmmaking capability built around a flagship smartphone.

## Why This Concept Works

Watchable tactile assembly turns a phone into a believable cinema camera in seconds.

## Visual Hook

Fingertips snap a compact SSD module onto the back of a machined cinema smartphone rig and lock the short right-angle USB-C cable.

## Required References

- `@PERSON_REFERENCE`: Filmmaker's hands (`@PERSON_REFERENCE`) wearing a matte-black utility shirt sleeve.
- `@PRODUCT_REFERENCE`: Machined matte-black aluminum smartphone cinema cage (`@PRODUCT_REFERENCE`) with side wooden grip, smartphone locked inside, and snap-on magnetic SSD module.
- `@LOCATION_REFERENCE`: Concrete industrial loft film studio (`@LOCATION_REFERENCE`) with soft diffused daylight and blurred light stands in background.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Filmmaker's hands (`@PERSON_REFERENCE`) wearing a matte-black utility shirt sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Concrete industrial loft film studio (`@LOCATION_REFERENCE`) with soft diffused daylight and blurred light stands in background)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Machined matte-black aluminum smartphone cinema cage (`@PRODUCT_REFERENCE`) with side wooden grip, smartphone locked inside, and snap-on magnetic SSD module)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Close-up 50mm shot as `@PERSON_REFERENCE` aligns and snaps the magnetic SSD cleanly onto the back plate of `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` plugs in the short right-angle USB-C cable and lifts `@PRODUCT_REFERENCE` smoothly by its side wooden handle into shooting posture.

## Main Production Prompt

### A. Video Objective
Show modular pro-filmmaking capability built around a flagship smartphone.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Filmmaker's hands (`@PERSON_REFERENCE`) wearing a matte-black utility shirt sleeve interacting naturally with Machined matte-black aluminum smartphone cinema cage (`@PRODUCT_REFERENCE`) with side wooden grip, smartphone locked inside, and snap-on magnetic SSD module.

### D. Environment, Physical Geography & Prop Continuity
Concrete industrial loft film studio (`@LOCATION_REFERENCE`) with soft diffused daylight and blurred light stands in background. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on smooth tabletop slider, 24fps, crisp mechanical detail.

### F. Lighting
Soft diffused studio window key (5200K) + crisp overhead rim highlighting machined black aluminum chamfers.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Close-up 50mm shot as `@PERSON_REFERENCE` aligns and snaps the magnetic SSD cleanly onto the back plate of `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` plugs in the short right-angle USB-C cable and lifts `@PRODUCT_REFERENCE` smoothly by its side wooden handle into shooting posture.

### H. Audio
Crisp magnetic snap, solid right-angle USB-C click, and quiet studio room tone. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid extra cables dangling, warped aluminum cage bars, distorted hands, or garbled screen UI.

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
- **Duration:** 15 seconds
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
