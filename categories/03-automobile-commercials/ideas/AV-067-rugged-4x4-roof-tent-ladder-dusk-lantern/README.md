# AV-067: The Hard-Shell Rooftop Tent Warm Dusk Ladder Climb

Category: Automobile and Vehicle Commercials
Subcategory: Overlanding & Roof Tents
Concept ID: AV-067
Target Audience: Overlanders, adventure couples, and 4x4 campers aged 24–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Camped on a silent desert canyon rim at dusk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` locks the telescoping aluminum ladder of a popped-open rooftop tent (`@PRODUCT_REFERENCE`) and climbs smoothly up into its warm amber-lit canvas shelter.

## Creative Objective

Sell elevated, cozy off-grid shelter anywhere a 4x4 can reach.

## Why This Concept Works

Warm glowing tent canvas against cool blue canyon twilight creates instant wanderlust.

## Visual Hook

A warm amber lantern glows inside a popped-open aluminum rooftop tent high above a quiet blue-hour desert canyon.

## Required References

- `@PERSON_REFERENCE`: Camper (`@PERSON_REFERENCE`) wearing a warm quilted down jacket and wool beanie.
- `@PRODUCT_REFERENCE`: Wedge-shaped matte-black aluminum hardshell rooftop tent (`@PRODUCT_REFERENCE`) popped open atop a matte-olive 4x4 SUV with telescoping black ladder and warm interior canvas glow.
- `@LOCATION_REFERENCE`: High desert canyon rim campsite at cool blue twilight dusk (`@LOCATION_REFERENCE`) overlooking vast canyon shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Camper (`@PERSON_REFERENCE`) wearing a warm quilted down jacket and wool beanie)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — High desert canyon rim campsite at cool blue twilight dusk (`@LOCATION_REFERENCE`) overlooking vast canyon shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wedge-shaped matte-black aluminum hardshell rooftop tent (`@PRODUCT_REFERENCE`) popped open atop a matte-olive 4x4 SUV with telescoping black ladder and warm interior canvas glow)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium-wide 35mm twilight shot as `@PERSON_REFERENCE` checks the telescoping aluminum ladder footing beside `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` climbs steadily up the rungs and ducks cleanly inside the glowing warm tent doorway.

## Main Production Prompt

### A. Video Objective
Sell elevated, cozy off-grid shelter anywhere a 4x4 can reach.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Camper (`@PERSON_REFERENCE`) wearing a warm quilted down jacket and wool beanie interacting naturally with Wedge-shaped matte-black aluminum hardshell rooftop tent (`@PRODUCT_REFERENCE`) popped open atop a matte-olive 4x4 SUV with telescoping black ladder and warm interior canvas glow.

### D. Environment, Physical Geography & Prop Continuity
High desert canyon rim campsite at cool blue twilight dusk (`@LOCATION_REFERENCE`) overlooking vast canyon shadows. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens on gentle slow tripod push-in, 24fps.

### F. Lighting
Cool blue twilight canyon sky (6500K) contrasted against cozy 2700K warm lantern glow inside the tent canvas.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium-wide 35mm twilight shot as `@PERSON_REFERENCE` checks the telescoping aluminum ladder footing beside `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` climbs steadily up the rungs and ducks cleanly inside the glowing warm tent doorway.

### H. Audio
Crisp aluminum ladder rung clicks, gentle canvas zipper pull, and vast quiet desert evening wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbling collapsing ladder, extra SUV wheels, garbled tent logos, or distorted climbing pose.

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
