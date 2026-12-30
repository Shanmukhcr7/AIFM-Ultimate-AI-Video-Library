# AV-011: The Matte-Sand Camper Van Pop-Top Lake Sunrise

Category: Automobile and Vehicle Commercials
Subcategory: Camper Vans & Adventure RV
Concept ID: AV-011
Target Audience: Van-lifers, digital nomads, and weekend explorers aged 24–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked quietly beside a mirror-calm alpine lake at sunrise (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides open the side door of a matte-sand camper van (`@PRODUCT_REFERENCE`) with its pop-top roof raised and steps out holding a warm mug.

## Creative Objective

Sell off-grid freedom and cozy dawn wake-ups anywhere nature allows.

## Why This Concept Works

Sliding-door lake reveals consistently trigger massive saves and shares across travel and automotive feeds.

## Visual Hook

Side sliding door glides open onto mirror-calm alpine lake mist as warm coffee steam rises beside an elevated camper pop-top.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) wearing a warm rust fleece pullover standing beside the open sliding van door.
- `@PRODUCT_REFERENCE`: Compact matte-sand 4x4 adventure camper van (`@PRODUCT_REFERENCE`) with canvas pop-top roof tent, matte-black awning, and all-terrain tires.
- `@LOCATION_REFERENCE`: Mirror-calm misty alpine lake gravel shore at golden sunrise (`@LOCATION_REFERENCE`) surrounded by silent evergreens.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) wearing a warm rust fleece pullover standing beside the open sliding van door)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Mirror-calm misty alpine lake gravel shore at golden sunrise (`@LOCATION_REFERENCE`) surrounded by silent evergreens)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact matte-sand 4x4 adventure camper van (`@PRODUCT_REFERENCE`) with canvas pop-top roof tent, matte-black awning, and all-terrain tires)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 35mm lateral glide along the matte-sand flank of `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE` slides the side door smoothly open onto the misty alpine lake.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` steps calmly onto the gravel shore holding a steaming enamel mug beneath the raised pop-top roof.

## Main Production Prompt

### A. Video Objective
Sell off-grid freedom and cozy dawn wake-ups anywhere nature allows.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) wearing a warm rust fleece pullover standing beside the open sliding van door interacting naturally with Compact matte-sand 4x4 adventure camper van (`@PRODUCT_REFERENCE`) with canvas pop-top roof tent, matte-black awning, and all-terrain tires.

### D. Environment, Physical Geography & Prop Continuity
Mirror-calm misty alpine lake gravel shore at golden sunrise (`@LOCATION_REFERENCE`) surrounded by silent evergreens. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens on smooth slow lateral slider beside the van flank, 24fps.

### F. Lighting
Soft golden sunrise glow (4100K) reflecting off still lake mist and warm matte-sand bodywork.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 35mm lateral glide along the matte-sand flank of `@PRODUCT_REFERENCE` as `@PERSON_REFERENCE` slides the side door smoothly open onto the misty alpine lake.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` steps calmly onto the gravel shore holding a steaming enamel mug beneath the raised pop-top roof.

### H. Audio
Crisp sliding van door roller glide, gentle gravel footsteps, and peaceful morning lake lapping. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked pop-top canvas, extra wheels, floating coffee steam artifacts, or garbled van decals.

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

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
