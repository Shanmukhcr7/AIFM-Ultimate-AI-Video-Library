# SE-077: The Folding Anodized Overhead Creator Desk Arm

Category: Smartphone and Electronics Advertisements
Subcategory: Creator & Education Gear
Concept ID: SE-077
Target Audience: Teachers, sketchbook artists, and unboxing creators aged 22–50
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a bright oak studio table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unfolds a compact folding aluminum overhead camera arm (`@PRODUCT_REFERENCE`) smoothly over an open sketchbook, positioning the 4K lens head directly downward.

## Creative Objective

Showcase instant zero-rigging overhead shooting for artists and educators.

## Why This Concept Works

Setting up overhead tripods is painful; a flat-folding desktop arm that deploys in two seconds sells itself.

## Visual Hook

A flat folded aluminum desk bar unfolds in two crisp articulated pivots into a rock-steady overhead camera rig.

## Required References

- `@PERSON_REFERENCE`: Creator's hands (`@PERSON_REFERENCE`) wearing a clean heather-oatmeal knit cuff.
- `@PRODUCT_REFERENCE`: Sleek folding anodized-silver aluminum overhead desk camera arm (`@PRODUCT_REFERENCE`) with weighted matte base and compact 4K downward-facing lens head.
- `@LOCATION_REFERENCE`: Bright minimalist studio oak table (`@LOCATION_REFERENCE`) with open blank sketchbook and fountain pen below.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator's hands (`@PERSON_REFERENCE`) wearing a clean heather-oatmeal knit cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright minimalist studio oak table (`@LOCATION_REFERENCE`) with open blank sketchbook and fountain pen below)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek folding anodized-silver aluminum overhead desk camera arm (`@PRODUCT_REFERENCE`) with weighted matte base and compact 4K downward-facing lens head)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm desk shot as `@PERSON_REFERENCE` lifts the folded arm of `@PRODUCT_REFERENCE` upward from its weighted base.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pivots the 4K lens head cleanly downward over the open sketchbook where it holds motionless.

## Main Production Prompt

### A. Video Objective
Showcase instant zero-rigging overhead shooting for artists and educators.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Creator's hands (`@PERSON_REFERENCE`) wearing a clean heather-oatmeal knit cuff interacting naturally with Sleek folding anodized-silver aluminum overhead desk camera arm (`@PRODUCT_REFERENCE`) with weighted matte base and compact 4K downward-facing lens head.

### D. Environment, Physical Geography & Prop Continuity
Bright minimalist studio oak table (`@LOCATION_REFERENCE`) with open blank sketchbook and fountain pen below. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at table three-quarter angle, 24fps, smooth arc settle.

### F. Lighting
Clean north-facing studio daylight (5400K) casting soft natural shadows across paper and brushed aluminum.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm desk shot as `@PERSON_REFERENCE` lifts the folded arm of `@PRODUCT_REFERENCE` upward from its weighted base.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pivots the 4K lens head cleanly downward over the open sketchbook where it holds motionless.

### H. Audio
Smooth damped aluminum friction-hinge whisper and quiet studio room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbling drooping arm, garbled sketchbook text, extra joints, or distorted fingers.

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
- **Duration:** 15 seconds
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
