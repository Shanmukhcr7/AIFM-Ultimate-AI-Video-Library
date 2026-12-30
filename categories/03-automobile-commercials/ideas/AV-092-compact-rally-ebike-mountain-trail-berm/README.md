# AV-092: The Matte-Graphite Full-Suspension E-MTB Berm Carve

Category: Automobile and Vehicle Commercials
Subcategory: E-MTB & Trail Mobility
Concept ID: AV-092
Target Audience: Mountain bikers and weekend trail riders aged 20–48
Recommended Platform: YouTube Shorts / TikTok / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Carving through a sunlit pine-forest red-dirt berm (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` leans a matte-graphite carbon E-MTB (`@PRODUCT_REFERENCE`) cleanly into the banked turn as Kashima-gold forks soak the compression.

## Creative Objective

Show nimble integrated-battery E-MTB suspension poise on steep forest berms.

## Why This Concept Works

Gold stanchions compressing in golden dappled pine light deliver instant trail-bike desire.

## Visual Hook

Low berm-side macro as Kashima-gold suspension forks compress smoothly into a sunlit red-dirt forest corner.

## Required References

- `@PERSON_REFERENCE`: Trail rider (`@PERSON_REFERENCE`) wearing a slate full-face trail helmet, riding goggles, and olive jersey.
- `@PRODUCT_REFERENCE`: Sleek integrated-battery matte-graphite carbon full-suspension E-MTB (`@PRODUCT_REFERENCE`) with Kashima-gold anodized suspension fork stanchions.
- `@LOCATION_REFERENCE`: Sunlit carved red-dirt pine forest trail berm (`@LOCATION_REFERENCE`) dappled with golden afternoon rays.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Trail rider (`@PERSON_REFERENCE`) wearing a slate full-face trail helmet, riding goggles, and olive jersey)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit carved red-dirt pine forest trail berm (`@LOCATION_REFERENCE`) dappled with golden afternoon rays)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek integrated-battery matte-graphite carbon full-suspension E-MTB (`@PRODUCT_REFERENCE`) with Kashima-gold anodized suspension fork stanchions)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm berm shot as `@PERSON_REFERENCE` enters the banked red-dirt corner leaning `@PRODUCT_REFERENCE` cleanly inward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the Kashima-gold fork compresses smoothly through the berm apex and rebounds cleanly onto the sunlit exit.

## Main Production Prompt

### A. Video Objective
Show nimble integrated-battery E-MTB suspension poise on steep forest berms.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Trail rider (`@PERSON_REFERENCE`) wearing a slate full-face trail helmet, riding goggles, and olive jersey interacting naturally with Sleek integrated-battery matte-graphite carbon full-suspension E-MTB (`@PRODUCT_REFERENCE`) with Kashima-gold anodized suspension fork stanchions.

### D. Environment, Physical Geography & Prop Continuity
Sunlit carved red-dirt pine forest trail berm (`@LOCATION_REFERENCE`) dappled with golden afternoon rays. Fixed spatial positions throughout.

### E. Cinematography
50mm low berm-apex pan tracking the rider cleanly through the banked turn, 24fps.

### F. Lighting
Warm afternoon forest sunbeams (4400K) backlighting light red trail dust behind rear knobby tire.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm berm shot as `@PERSON_REFERENCE` enters the banked red-dirt corner leaning `@PRODUCT_REFERENCE` cleanly inward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the Kashima-gold fork compresses smoothly through the berm apex and rebounds cleanly onto the sunlit exit.

### H. Audio
Crisp knobby tire grip slicing packed red dirt, damped suspension air-whoosh, and subtle freewheel buzz. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant bulky external battery bricks, bent forks, crashing rider, or extra wheels.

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
