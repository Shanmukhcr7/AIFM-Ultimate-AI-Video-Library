# AV-082: The Varnished Nardi Wood Wheel Alpine Hairpin Turn

Category: Automobile and Vehicle Commercials
Subcategory: Heritage Grand Touring
Concept ID: AV-082
Target Audience: Classic car collectors and vintage driving purists aged 28–65
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit vintage grand tourer cruising an alpine pass (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` turns a polished mahogany wood-rimmed steering wheel (`@PRODUCT_REFERENCE`) smoothly through a sweeping mountain bend.

## Creative Objective

Distill timeless analog wood-and-chrome driving romance.

## Why This Concept Works

Mahogany wood grain, brushed spokes, and cognac gloves against alpine sunshine never go out of style.

## Visual Hook

Cognac leather driving gloves feed a varnished mahogany steering wheel smoothly through a sunlit alpine hairpin.

## Required References

- `@PERSON_REFERENCE`: Driver's gloved hands (`@PERSON_REFERENCE`) wearing cognac-tan lambskin driving gloves.
- `@PRODUCT_REFERENCE`: Polished mahogany wood-rimmed three-spoke brushed-aluminum classic steering wheel (`@PRODUCT_REFERENCE`) above crisp analog Smiths-style chrome-bezel dials.
- `@LOCATION_REFERENCE`: Sunlit winding Swiss alpine pass road (`@LOCATION_REFERENCE`) visible brightly ahead through the clean windshield.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver's gloved hands (`@PERSON_REFERENCE`) wearing cognac-tan lambskin driving gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit winding Swiss alpine pass road (`@LOCATION_REFERENCE`) visible brightly ahead through the clean windshield)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Polished mahogany wood-rimmed three-spoke brushed-aluminum classic steering wheel (`@PRODUCT_REFERENCE`) above crisp analog Smiths-style chrome-bezel dials)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm interior shot as `@PERSON_REFERENCE`'s cognac-gloved hands rest at 9-and-3 on `@PRODUCT_REFERENCE` approaching a sunlit alpine curve.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` feeds the mahogany wheel smoothly left around the bend as alpine peaks swing cleanly across the windshield.

## Main Production Prompt

### A. Video Objective
Distill timeless analog wood-and-chrome driving romance.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver's gloved hands (`@PERSON_REFERENCE`) wearing cognac-tan lambskin driving gloves interacting naturally with Polished mahogany wood-rimmed three-spoke brushed-aluminum classic steering wheel (`@PRODUCT_REFERENCE`) above crisp analog Smiths-style chrome-bezel dials.

### D. Environment, Physical Geography & Prop Continuity
Sunlit winding Swiss alpine pass road (`@LOCATION_REFERENCE`) visible brightly ahead through the clean windshield. Fixed spatial positions throughout.

### E. Cinematography
50mm interior shoulder-level cinema lens aimed slightly forward across wheel and pass, 24fps.

### F. Lighting
Bright crisp golden-morning alpine sunbeams (4600K) catching glossy varnished mahogany rim.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm interior shot as `@PERSON_REFERENCE`'s cognac-gloved hands rest at 9-and-3 on `@PRODUCT_REFERENCE` approaching a sunlit alpine curve.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` feeds the mahogany wheel smoothly left around the bend as alpine peaks swing cleanly across the windshield.

### H. Audio
Warm classic twin-cam exhaust purr, gentle wind past chrome quarter-vent glass, and subtle leather-on-wood grip whisper. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid modern plastic airbag wheel, garbled analog dial numbers, extra spokes, or distorted gloves.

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
