# AV-088: The Electric Mini-Van Pop-Up Street Espresso Bar

Category: Automobile and Vehicle Commercials
Subcategory: Commercial EVs & Small Business
Concept ID: AV-088
Target Audience: Specialty coffee founders, pop-up entrepreneurs, and small-biz owners aged 24–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Parked in a sunlit morning farmer's market plaza (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flips open the gullwing side serving hatch of a matte-cream electric van (`@PRODUCT_REFERENCE`), lowers the oak counter lip, and pulls a fresh morning espresso.

## Creative Objective

Inspire mobile coffee & micro-retail founders with quiet emission-free street setup.

## Why This Concept Works

Silent electric power running a brass espresso machine without a noisy gas generator is a dream for market vendors.

## Visual Hook

Fingertips push up a matte-cream electric van side canopy—transforming a zero-emission van into a sunlit street espresso bar.

## Required References

- `@PERSON_REFERENCE`: Barista founder (`@PERSON_REFERENCE`) wearing a clean olive canvas apron over a crisp white tee.
- `@PRODUCT_REFERENCE`: Compact matte-cream electric urban service van (`@PRODUCT_REFERENCE`) with flip-up gullwing side serving canopy revealing a warm oak espresso counter and brass machine.
- `@LOCATION_REFERENCE`: Sunlit cobblestone weekend farmer's market plaza (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Barista founder (`@PERSON_REFERENCE`) wearing a clean olive canvas apron over a crisp white tee)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit cobblestone weekend farmer's market plaza (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact matte-cream electric urban service van (`@PRODUCT_REFERENCE`) with flip-up gullwing side serving canopy revealing a warm oak espresso counter and brass machine)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` lifts the gullwing side canopy of `@PRODUCT_REFERENCE` smoothly upward on gas struts.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` wipes the warm oak serving counter cleanly and sets a fresh ceramic espresso cup onto the ledge.

## Main Production Prompt

### A. Video Objective
Inspire mobile coffee & micro-retail founders with quiet emission-free street setup.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Barista founder (`@PERSON_REFERENCE`) wearing a clean olive canvas apron over a crisp white tee interacting naturally with Compact matte-cream electric urban service van (`@PRODUCT_REFERENCE`) with flip-up gullwing side serving canopy revealing a warm oak espresso counter and brass machine.

### D. Environment, Physical Geography & Prop Continuity
Sunlit cobblestone weekend farmer's market plaza (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens at market-street eye level, 24fps, warm morning pacing.

### F. Lighting
Warm crisp morning sunlight (4700K) grazing matte-cream bodywork, warm oak counter, and polished brass.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Medium 35mm shot as `@PERSON_REFERENCE` lifts the gullwing side canopy of `@PRODUCT_REFERENCE` smoothly upward on gas struts.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` wipes the warm oak serving counter cleanly and sets a fresh ceramic espresso cup onto the ledge.

### H. Audio
Smooth gas-strut canopy lift, soft wood counter fold tap, subtle espresso steam hiss, and cheerful quiet morning plaza murmur. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid noisy gas generators, garbled menu board text, crooked canopy door, or distorted hands.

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
