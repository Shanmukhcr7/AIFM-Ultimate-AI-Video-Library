# SE-096: The Pocket Satellite SOS Messenger Alpine Pack Clip

Category: Smartphone and Electronics Advertisements
Subcategory: Outdoor & Off-Grid Tech
Concept ID: SE-096
Target Audience: Thru-hikers, mountaineers, and remote backcountry travelers aged 22–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing along a high granite alpine ridge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` clips a compact olive satellite communicator (`@PRODUCT_REFERENCE`) securely onto their backpack shoulder daisy-chain with an anodized carabiner.

## Creative Objective

Show ultralight backcountry safety that travels effortlessly outside the pack for clear sky view.

## Why This Concept Works

Every mountaineer knows shoulder-strap sky clearance matters; clipping it cleanly into place tells the whole story.

## Visual Hook

Fingertips clip a palm-sized satellite communicator securely onto an alpine pack shoulder loop overlooking endless snow-dusted peaks.

## Required References

- `@PERSON_REFERENCE`: Mountaineer (`@PERSON_REFERENCE`) wearing a slate technical shell and insulated climbing pack.
- `@PRODUCT_REFERENCE`: Thumb-sized rugged olive-and-charcoal satellite communicator (`@PRODUCT_REFERENCE`) with stubby ceramic patch antenna and anodized titanium carabiner.
- `@LOCATION_REFERENCE`: High granite alpine ridge overlooking jagged snow-dusted peaks (`@LOCATION_REFERENCE`) under crisp thin mountain air.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Mountaineer (`@PERSON_REFERENCE`) wearing a slate technical shell and insulated climbing pack)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — High granite alpine ridge overlooking jagged snow-dusted peaks (`@LOCATION_REFERENCE`) under crisp thin mountain air)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thumb-sized rugged olive-and-charcoal satellite communicator (`@PRODUCT_REFERENCE`) with stubby ceramic patch antenna and anodized titanium carabiner)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium close-up 50mm shot as `@PERSON_REFERENCE` guides the titanium carabiner gate of `@PRODUCT_REFERENCE` onto the backpack shoulder daisy-chain.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the carabiner gate snaps cleanly shut as `@PRODUCT_REFERENCE` hangs steady facing the open alpine sky.

## Main Production Prompt

### A. Video Objective
Show ultralight backcountry safety that travels effortlessly outside the pack for clear sky view.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Mountaineer (`@PERSON_REFERENCE`) wearing a slate technical shell and insulated climbing pack interacting naturally with Thumb-sized rugged olive-and-charcoal satellite communicator (`@PRODUCT_REFERENCE`) with stubby ceramic patch antenna and anodized titanium carabiner.

### D. Environment, Physical Geography & Prop Continuity
High granite alpine ridge overlooking jagged snow-dusted peaks (`@LOCATION_REFERENCE`) under crisp thin mountain air. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at shoulder-strap height, 24fps, crisp peak bokeh behind.

### F. Lighting
Crisp high-altitude morning sunlight (5700K) catching matte olive polymer and snow-dusted peaks.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium close-up 50mm shot as `@PERSON_REFERENCE` guides the titanium carabiner gate of `@PRODUCT_REFERENCE` onto the backpack shoulder daisy-chain.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the carabiner gate snaps cleanly shut as `@PRODUCT_REFERENCE` hangs steady facing the open alpine sky.

### H. Audio
Crisp titanium carabiner gate snap, nylon pack strap tug, and crisp high-altitude mountain wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant bulky 1990s sat-phone antennas, garbled tiny screen text, floating carabiner, or distorted hands.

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
