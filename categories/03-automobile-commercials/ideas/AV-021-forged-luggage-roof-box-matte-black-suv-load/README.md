# AV-021: The Low-Profile Aerodynamic Roof Box Dual-Side Lift

Category: Automobile and Vehicle Commercials
Subcategory: Touring Accessories & SUVs
Concept ID: AV-021
Target Audience: Skiers, road-tripping families, and outdoor gear buyers aged 26–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside a silver touring SUV at an alpine trailhead (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` unlocks the side latch of a low-profile aerodynamic roof box (`@PRODUCT_REFERENCE`) and lifts the sculpted lid smoothly on internal gas struts.

## Creative Objective

Showcase effortless dual-side cargo access and wind-tunnel-clean roof integration.

## Why This Concept Works

Every ski family appreciates one-handed gas-strut roof access without awkward reaching.

## Visual Hook

One fingertip turn of a flush key latch pops a sleek matte-black roof box open smoothly on dual gas struts.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) wearing a clean navy down vest over a cream knit sweater.
- `@PRODUCT_REFERENCE`: Ultra-sleek matte-black sculpted aerodynamic hardshell roof cargo box (`@PRODUCT_REFERENCE`) mounted flush on low crossbars atop a silver touring SUV.
- `@LOCATION_REFERENCE`: Crisp sunlit gravel alpine trailhead parking pad (`@LOCATION_REFERENCE`) bordered by tall evergreens.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) wearing a clean navy down vest over a cream knit sweater)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp sunlit gravel alpine trailhead parking pad (`@LOCATION_REFERENCE`) bordered by tall evergreens)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-sleek matte-black sculpted aerodynamic hardshell roof cargo box (`@PRODUCT_REFERENCE`) mounted flush on low crossbars atop a silver touring SUV)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` turns the recessed side latch on `@PRODUCT_REFERENCE` and lifts the edge slightly.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, internal gas struts raise the matte-black upper shell smoothly open to full angle while holding rock-steady.

## Main Production Prompt

### A. Video Objective
Showcase effortless dual-side cargo access and wind-tunnel-clean roof integration.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) wearing a clean navy down vest over a cream knit sweater interacting naturally with Ultra-sleek matte-black sculpted aerodynamic hardshell roof cargo box (`@PRODUCT_REFERENCE`) mounted flush on low crossbars atop a silver touring SUV.

### D. Environment, Physical Geography & Prop Continuity
Crisp sunlit gravel alpine trailhead parking pad (`@LOCATION_REFERENCE`) bordered by tall evergreens. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at roof-line three-quarter angle, 24fps.

### F. Lighting
Crisp morning mountain sunlight (5200K) tracing sculpted matte-black roof-box ridges.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` turns the recessed side latch on `@PRODUCT_REFERENCE` and lifts the edge slightly.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, internal gas struts raise the matte-black upper shell smoothly open to full angle while holding rock-steady.

### H. Audio
Crisp latch click, smooth damped gas-strut hiss, and quiet morning pine mountain breeze. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid warped flimsy lid, broken struts, extra roof bars, or distorted hands.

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
