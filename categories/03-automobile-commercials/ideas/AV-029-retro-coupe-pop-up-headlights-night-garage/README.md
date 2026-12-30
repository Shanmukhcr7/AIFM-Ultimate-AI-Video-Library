# AV-029: The Classic Pop-Up Headlamp Night Garage Awakening

Category: Automobile and Vehicle Commercials
Subcategory: Heritage & Car Culture
Concept ID: AV-029
Target Audience: JDM & 90s sports car enthusiasts and car-culture creators aged 18–45
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a moody concrete home garage at night (`@LOCATION_REFERENCE`), a crimson wedge-era sports coupe (`@PRODUCT_REFERENCE`) flips open its retractable pop-up headlights cleanly and illuminates warm halogen beams across the floor.

## Creative Objective

Tap into pure automotive nostalgia and mechanical character.

## Why This Concept Works

Pop-up headlights remain one of the most viral, beloved mechanical moments in online car culture.

## Visual Hook

Smooth crimson hood panels pivot upward silently—waking classic rectangular glass pop-up headlights in a moody night garage.

## Required References

- `@PRODUCT_REFERENCE`: Mint-condition crimson-red wedge-era sports coupe (`@PRODUCT_REFERENCE`) with flush retractable pop-up headlamps and black rubberized chin spoiler.
- `@LOCATION_REFERENCE`: Moody dimly lit concrete home workshop garage at night (`@LOCATION_REFERENCE`) with single warm overhead work light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody dimly lit concrete home workshop garage at night (`@LOCATION_REFERENCE`) with single warm overhead work light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Mint-condition crimson-red wedge-era sports coupe (`@PRODUCT_REFERENCE`) with flush retractable pop-up headlamps and black rubberized chin spoiler)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm front-three-quarter shot of `@PRODUCT_REFERENCE` sitting sleek and flush in the dim garage.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, both retractable headlamp pods pivot smoothly upward and ignite warm halogen beams across the concrete floor.

## Main Production Prompt

### A. Video Objective
Tap into pure automotive nostalgia and mechanical character.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Mint-condition crimson-red wedge-era sports coupe (`@PRODUCT_REFERENCE`) with flush retractable pop-up headlamps and black rubberized chin spoiler.

### D. Environment, Physical Geography & Prop Continuity
Moody dimly lit concrete home workshop garage at night (`@LOCATION_REFERENCE`) with single warm overhead work light. Fixed spatial positions throughout.

### E. Cinematography
50mm low hood-height tripod slider gliding gently left-to-right, 24fps.

### F. Lighting
Dim warm 3200K overhead garage bulb + warm 3400K halogen headlamp beams cutting garage shadow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm front-three-quarter shot of `@PRODUCT_REFERENCE` sitting sleek and flush in the dim garage.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, both retractable headlamp pods pivot smoothly upward and ignite warm halogen beams across the concrete floor.

### H. Audio
Crisp mechanical electric-motor whir-clunk of pop-up pods followed by warm relay click. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid asymmetrical crooked headlamps, melting hood seams, garbled license plates, or modern LED strips.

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
