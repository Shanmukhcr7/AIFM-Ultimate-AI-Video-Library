# AV-094: The Acoustic Mesh Wind Deflector Coastal Twilight

Category: Automobile and Vehicle Commercials
Subcategory: Convertibles & Open-Air Comfort
Concept ID: AV-094
Target Audience: Convertible grand-tourer buyers aged 32–62
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising calmly along a blue-hour coastal promenade (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` raises the motorized woven-mesh wind deflector (`@PRODUCT_REFERENCE`) behind the headrests of a pearl-grey convertible, keeping the cabin serene.

## Creative Objective

Show year-round draft-free open-top grand-touring comfort.

## Why This Concept Works

Showing a silk scarf stay calm instead of whipping violently proves wind-deflector engineering visually.

## Visual Hook

A motorized tailored mesh wind deflector rises silently behind leather headrests—calming open-air cabin breeze at twilight.

## Required References

- `@PERSON_REFERENCE`: Driver (`@PERSON_REFERENCE`) wearing a tailored cream silk scarf and dark wool blazer seated calmly in the driver seat.
- `@PRODUCT_REFERENCE`: Sculpted pearl-grey four-seat luxury convertible (`@PRODUCT_REFERENCE`) with motorized woven-mesh rear wind deflector rising cleanly behind front headrests.
- `@LOCATION_REFERENCE`: Scenic coastal twilight promenade (`@LOCATION_REFERENCE`) overlooking calm blue-hour ocean horizon.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver (`@PERSON_REFERENCE`) wearing a tailored cream silk scarf and dark wool blazer seated calmly in the driver seat)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Scenic coastal twilight promenade (`@LOCATION_REFERENCE`) overlooking calm blue-hour ocean horizon)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted pearl-grey four-seat luxury convertible (`@PRODUCT_REFERENCE`) with motorized woven-mesh rear wind deflector rising cleanly behind front headrests)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Three-quarter 50mm shot behind `@PERSON_REFERENCE` as the folded rear wind deflector of `@PRODUCT_REFERENCE` begins rising smoothly behind the leather headrests.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the woven mesh locks taut upright as `@PERSON_REFERENCE` cruises calmly along the ocean promenade with minimal hair/scarf turbulence.

## Main Production Prompt

### A. Video Objective
Show year-round draft-free open-top grand-touring comfort.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver (`@PERSON_REFERENCE`) wearing a tailored cream silk scarf and dark wool blazer seated calmly in the driver seat interacting naturally with Sculpted pearl-grey four-seat luxury convertible (`@PRODUCT_REFERENCE`) with motorized woven-mesh rear wind deflector rising cleanly behind front headrests.

### D. Environment, Physical Geography & Prop Continuity
Scenic coastal twilight promenade (`@LOCATION_REFERENCE`) overlooking calm blue-hour ocean horizon. Fixed spatial positions throughout.

### E. Cinematography
50mm rear-three-quarter interior-to-horizon cinema lens, 24fps.

### F. Lighting
Cool blue-hour coastal twilight (6200K) warmed gently by soft dashboard ambient glow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Three-quarter 50mm shot behind `@PERSON_REFERENCE` as the folded rear wind deflector of `@PRODUCT_REFERENCE` begins rising smoothly behind the leather headrests.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the woven mesh locks taut upright as `@PERSON_REFERENCE` cruises calmly along the ocean promenade with minimal hair/scarf turbulence.

### H. Audio
Whisper-quiet electric deflector motor hum, gentle ocean twilight breeze outside, and serene cabin hush. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid torn sagging mesh, violent hair whipping glitch, garbled plates, or distorted headrests.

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
