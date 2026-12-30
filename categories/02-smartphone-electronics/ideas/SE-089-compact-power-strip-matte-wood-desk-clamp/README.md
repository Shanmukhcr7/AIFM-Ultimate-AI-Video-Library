# SE-089: The Under-Desk Matte Aluminum Power Bar Clamp

Category: Smartphone and Electronics Advertisements
Subcategory: Power & Desk Organization
Concept ID: SE-089
Target Audience: Home-office builders and clean-desk minimalists aged 22–50
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At the edge of a solid-oak standing desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` tightens the thumb-screw clamp of a slim aluminum power bar (`@PRODUCT_REFERENCE`) cleanly onto the desk lip and plugs in a single USB-C cable.

## Creative Objective

Show zero-drill clamp convenience and tidy front-facing USB-C access.

## Why This Concept Works

Every desk builder hates crawling under desks to plug in chargers; edge-clamping solves it in seconds.

## Visual Hook

Fingertips clamp a slim matte-black aluminum power bar flush onto the rear edge of an oak desk—keeping power accessible without tabletop clutter.

## Required References

- `@PERSON_REFERENCE`: Creator's hands (`@PERSON_REFERENCE`) wearing a clean slate workshirt cuff.
- `@PRODUCT_REFERENCE`: Slim matte-black anodized aluminum desktop-edge power bar (`@PRODUCT_REFERENCE`) with recessed thumb-screw desk clamp and dual front USB-C PD ports.
- `@LOCATION_REFERENCE`: Clean solid-oak standing desk edge (`@LOCATION_REFERENCE`) bathed in crisp studio daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator's hands (`@PERSON_REFERENCE`) wearing a clean slate workshirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean solid-oak standing desk edge (`@LOCATION_REFERENCE`) bathed in crisp studio daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Slim matte-black anodized aluminum desktop-edge power bar (`@PRODUCT_REFERENCE`) with recessed thumb-screw desk clamp and dual front USB-C PD ports)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` slides `@PRODUCT_REFERENCE` onto the oak desk lip and turns the knurled thumb clamp snug.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` plugs a braided USB-C cable cleanly into the front port of `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Show zero-drill clamp convenience and tidy front-facing USB-C access.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Creator's hands (`@PERSON_REFERENCE`) wearing a clean slate workshirt cuff interacting naturally with Slim matte-black anodized aluminum desktop-edge power bar (`@PRODUCT_REFERENCE`) with recessed thumb-screw desk clamp and dual front USB-C PD ports.

### D. Environment, Physical Geography & Prop Continuity
Clean solid-oak standing desk edge (`@LOCATION_REFERENCE`) bathed in crisp studio daylight. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at desk-edge level, 24fps, crisp mechanical clamp focus.

### F. Lighting
Clean studio daylight (5200K) grazing oak wood edge and matte black anodized aluminum.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Close-up 50mm shot as `@PERSON_REFERENCE` slides `@PRODUCT_REFERENCE` onto the oak desk lip and turns the knurled thumb clamp snug.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` plugs a braided USB-C cable cleanly into the front port of `@PRODUCT_REFERENCE`.

### H. Audio
Crisp metal thumb-screw turn, solid rubber pad grip against oak, and clean USB-C click. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked falling clamp, tangled floor wires, garbled wattage text, or distorted fingers.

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
