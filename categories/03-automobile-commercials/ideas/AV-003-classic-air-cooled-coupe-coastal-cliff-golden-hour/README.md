# AV-003: The Silver Classic Sport Coupe Coastal Cliff Golden Hour

Category: Automobile and Vehicle Commercials
Subcategory: Heritage & Sports Cars
Concept ID: AV-003
Target Audience: Classic car collectors, driving purists, and luxury lifestyle viewers aged 28–60
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Along a winding golden-hour coastal cliff road (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pilots a liquid-silver classic sport coupe (`@PRODUCT_REFERENCE`) smoothly around a sweeping ocean overlook curve.

## Creative Objective

Celebrate pure analog driving romance and timeless automotive silhouette.

## Why This Concept Works

Liquid-silver paint catching golden ocean sunbeams on a winding cliff road is timeless automotive cinema.

## Visual Hook

Golden sunlight wraps cleanly around iconic liquid-silver front fenders as a classic sport coupe carves smoothly along a coastal cliff.

## Required References

- `@PERSON_REFERENCE`: Driver (`@PERSON_REFERENCE`) wearing a clean espresso suede jacket and vintage driving gloves.
- `@PRODUCT_REFERENCE`: Timeless liquid-silver classic rear-engine sport coupe (`@PRODUCT_REFERENCE`) with round chrome headlamps, Fuchs-style wheels, and tan leather cabin.
- `@LOCATION_REFERENCE`: Winding two-lane coastal cliffside asphalt road (`@LOCATION_REFERENCE`) above sparkling golden-hour Pacific surf.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver (`@PERSON_REFERENCE`) wearing a clean espresso suede jacket and vintage driving gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Winding two-lane coastal cliffside asphalt road (`@LOCATION_REFERENCE`) above sparkling golden-hour Pacific surf)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Timeless liquid-silver classic rear-engine sport coupe (`@PRODUCT_REFERENCE`) with round chrome headlamps, Fuchs-style wheels, and tan leather cabin)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm side-tracking shot along the sweeping silver fender and chrome headlamp bezel of `@PRODUCT_REFERENCE` cruising beside sunlit ocean cliffs.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle arc around the rear decklid as `@PRODUCT_REFERENCE` curves smoothly away toward the glowing golden coastal horizon.

## Main Production Prompt

### A. Video Objective
Celebrate pure analog driving romance and timeless automotive silhouette.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver (`@PERSON_REFERENCE`) wearing a clean espresso suede jacket and vintage driving gloves interacting naturally with Timeless liquid-silver classic rear-engine sport coupe (`@PRODUCT_REFERENCE`) with round chrome headlamps, Fuchs-style wheels, and tan leather cabin.

### D. Environment, Physical Geography & Prop Continuity
Winding two-lane coastal cliffside asphalt road (`@LOCATION_REFERENCE`) above sparkling golden-hour Pacific surf. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema tracking shot gliding smoothly beside the front fender and driver window, 24fps.

### F. Lighting
Rich 3800K golden-hour ocean sunbeams wrapping smoothly over silver metallic curves.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm side-tracking shot along the sweeping silver fender and chrome headlamp bezel of `@PRODUCT_REFERENCE` cruising beside sunlit ocean cliffs.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle arc around the rear decklid as `@PRODUCT_REFERENCE` curves smoothly away toward the glowing golden coastal horizon.

### H. Audio
Crisp mechanical air-cooled flat-six purr, gentle wind rush past window glass, and distant ocean surf. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid modern plastic body kits, warped spinning rims, garbled license plates, or distorted driver hands.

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
