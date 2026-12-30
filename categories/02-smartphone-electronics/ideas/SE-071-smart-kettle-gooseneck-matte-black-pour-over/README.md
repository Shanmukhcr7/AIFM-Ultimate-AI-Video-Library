# SE-071: The Matte-Black Precision Smart Gooseneck Kettle Pour

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Kitchen & Lifestyle Tech
Concept ID: SE-071
Target Audience: Specialty coffee enthusiasts and modern home tech buyers aged 24–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit Scandinavian oak counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts a matte-black smart gooseneck kettle (`@PRODUCT_REFERENCE`) off its slim base and pours a calm, controlled spiral stream into a glass coffee dripper.

## Creative Objective

Show precision flow-rate balance and calm morning ritual aesthetics.

## Why This Concept Works

Steady slow-pour gooseneck coffee content consistently wins high watch-time and saves on Reels.

## Visual Hook

Morning sunbeams catch delicate rising steam as a matte-black gooseneck spout pours a razor-steady water stream into blooming coffee grounds.

## Required References

- `@PERSON_REFERENCE`: Home barista (`@PERSON_REFERENCE`) wearing a clean oatmeal linen shirt cuff.
- `@PRODUCT_REFERENCE`: Sculpted matte-black precision variable-temp electric gooseneck kettle (`@PRODUCT_REFERENCE`) with walnut handle and thin minimalist base (screen off).
- `@LOCATION_REFERENCE`: Sunlit Scandinavian oak kitchen counter (`@LOCATION_REFERENCE`) with glass V60 pour-over dripper resting atop a ceramic mug.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Home barista (`@PERSON_REFERENCE`) wearing a clean oatmeal linen shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Scandinavian oak kitchen counter (`@LOCATION_REFERENCE`) with glass V60 pour-over dripper resting atop a ceramic mug)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted matte-black precision variable-temp electric gooseneck kettle (`@PRODUCT_REFERENCE`) with walnut handle and thin minimalist base (screen off))
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium close-up 50mm shot as `@PERSON_REFERENCE` grips the walnut handle of `@PRODUCT_REFERENCE` and lifts it cleanly off its slim base.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts `@PRODUCT_REFERENCE` smoothly, pouring a thin steady arc of steaming water into the glass V60 dripper.

## Main Production Prompt

### A. Video Objective
Show precision flow-rate balance and calm morning ritual aesthetics.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Home barista (`@PERSON_REFERENCE`) wearing a clean oatmeal linen shirt cuff interacting naturally with Sculpted matte-black precision variable-temp electric gooseneck kettle (`@PRODUCT_REFERENCE`) with walnut handle and thin minimalist base (screen off).

### D. Environment, Physical Geography & Prop Continuity
Sunlit Scandinavian oak kitchen counter (`@LOCATION_REFERENCE`) with glass V60 pour-over dripper resting atop a ceramic mug. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema prime at 24fps, smooth slow push-in toward spout and steam.

### F. Lighting
Warm morning window backlight (4600K) illuminating delicate rising steam curls cleanly.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium close-up 50mm shot as `@PERSON_REFERENCE` grips the walnut handle of `@PRODUCT_REFERENCE` and lifts it cleanly off its slim base.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tilts `@PRODUCT_REFERENCE` smoothly, pouring a thin steady arc of steaming water into the glass V60 dripper.

### H. Audio
Gentle boiling kettle quiet hiss, delicate steaming water trickle over fresh coffee grounds, and peaceful morning room tone. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid splashing messy water, garbled LED base numbers, bent gooseneck spout, or extra handles.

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
