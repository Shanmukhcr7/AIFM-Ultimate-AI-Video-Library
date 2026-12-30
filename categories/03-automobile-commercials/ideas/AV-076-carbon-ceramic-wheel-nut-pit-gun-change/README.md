# AV-076: The Center-Lock Forged Wheel Pit-Stop Torque Snap

Category: Automobile and Vehicle Commercials
Subcategory: Motorsport & Pit Engineering
Concept ID: AV-076
Target Audience: Motorsport fans, F1/GT3 viewers, and track builders aged 18–48
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a crisp endurance pit box (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slams a compact pneumatic impact gun cleanly onto a red anodized center-lock nut (`@PRODUCT_REFERENCE`), torquing the forged track wheel home in one crisp burst.

## Creative Objective

Capture authentic endurance-racing mechanical urgency and center-lock precision.

## Why This Concept Works

The unmistakable high-pitched pneumatic zip of a center-lock pit stop is pure motorsport adrenaline.

## Visual Hook

Macro close-up of a pneumatic pit gun slamming onto an anodized red center-lock nut—tightening in half a second.

## Required References

- `@PERSON_REFERENCE`: Pit mechanic's gloved hands (`@PERSON_REFERENCE`) wearing fireproof matte-black racing suit cuffs.
- `@PRODUCT_REFERENCE`: Anodized red billet center-lock wheel nut (`@PRODUCT_REFERENCE`) securing a satin-black forged magnesium GT3 track wheel.
- `@LOCATION_REFERENCE`: Crisp concrete endurance pit box (`@LOCATION_REFERENCE`) lit by cool overhead garage work lights.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Pit mechanic's gloved hands (`@PERSON_REFERENCE`) wearing fireproof matte-black racing suit cuffs)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp concrete endurance pit box (`@LOCATION_REFERENCE`) lit by cool overhead garage work lights)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Anodized red billet center-lock wheel nut (`@PRODUCT_REFERENCE`) securing a satin-black forged magnesium GT3 track wheel)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns the pneumatic socket cleanly onto the red center-lock nut of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the gun delivers one razor-sharp torque burst and pulls cleanly away, leaving the red nut locked flush.

## Main Production Prompt

### A. Video Objective
Capture authentic endurance-racing mechanical urgency and center-lock precision.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Pit mechanic's gloved hands (`@PERSON_REFERENCE`) wearing fireproof matte-black racing suit cuffs interacting naturally with Anodized red billet center-lock wheel nut (`@PRODUCT_REFERENCE`) securing a satin-black forged magnesium GT3 track wheel.

### D. Environment, Physical Geography & Prop Continuity
Crisp concrete endurance pit box (`@LOCATION_REFERENCE`) lit by cool overhead garage work lights. Fixed spatial positions throughout.

### E. Cinematography
85mm low wheel-hub macro locked steadily on the axle, 24fps.

### F. Lighting
Bright cool overhead pit-box LEDs (5600K) catching anodized red billet metal and matte magnesium spokes.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` aligns the pneumatic socket cleanly onto the red center-lock nut of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the gun delivers one razor-sharp torque burst and pulls cleanly away, leaving the red nut locked flush.

### H. Audio
Crisp unmistakable pneumatic pit-gun zip-bzzzt burst and solid metallic lock snap. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked misaligned wheel, extra lug bolts, garbled tire logos, or distorted gloves.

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
