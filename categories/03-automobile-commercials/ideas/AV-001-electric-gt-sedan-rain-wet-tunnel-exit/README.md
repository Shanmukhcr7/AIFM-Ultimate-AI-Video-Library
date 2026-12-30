# AV-001: The Matte-Graphite Electric GT Wet Tunnel Dawn Exit

Category: Automobile and Vehicle Commercials
Subcategory: Electric Vehicles & Performance
Concept ID: AV-001
Target Audience: EV performance buyers and automotive design enthusiasts aged 26–52
Recommended Platform: YouTube / Instagram Reels / Commercial Broadcast (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Emerging silently from a concrete mountain tunnel (`@LOCATION_REFERENCE`), a matte-graphite electric GT sedan (`@PRODUCT_REFERENCE`) glides smoothly across rain-slicked dawn asphalt with warm amber tunnel lights reflecting across its sculpted hood.

## Creative Objective

Showcase whisper-quiet electric torque, sculpted aerodynamics, and crisp lightbar identity.

## Why This Concept Works

The tunnel-to-coast lighting transition creates natural high-contrast automotive reflections without CGI clutter.

## Visual Hook

Razor-thin horizontal LED headlights slice through cool tunnel mist before emerging cleanly onto wet coastal dawn asphalt.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted matte-graphite 4-door electric GT sedan (`@PRODUCT_REFERENCE`) with razor-thin horizontal LED lightbar, forged dark-alloy wheels, and flush door handles.
- `@LOCATION_REFERENCE`: Smooth concrete mountain highway tunnel mouth opening onto a misty wet coastal viaduct at dawn (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/vehicle-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Smooth concrete mountain highway tunnel mouth opening onto a misty wet coastal viaduct at dawn (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted matte-graphite 4-door electric GT sedan (`@PRODUCT_REFERENCE`) with razor-thin horizontal LED lightbar, forged dark-alloy wheels, and flush door handles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Low tracking shot gliding backward ahead of `@PRODUCT_REFERENCE` as its razor-thin LED lightbar emerges from warm tunnel shadow into dawn mist.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth side-three-quarter arc revealing rotating forged alloy wheels kicking fine water spray across the wet coastal viaduct.

## Main Production Prompt

### A. Video Objective
Showcase whisper-quiet electric torque, sculpted aerodynamics, and crisp lightbar identity.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted matte-graphite 4-door electric GT sedan (`@PRODUCT_REFERENCE`) with razor-thin horizontal LED lightbar, forged dark-alloy wheels, and flush door handles.

### D. Environment, Physical Geography & Prop Continuity
Smooth concrete mountain highway tunnel mouth opening onto a misty wet coastal viaduct at dawn (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm low-slung tracking arm shot hovering 18 inches above wet asphalt, 24fps.

### F. Lighting
Warm 3200K sodium tunnel overhead strips transitioning cleanly into cool 6200K misty dawn sky reflections.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Low tracking shot gliding backward ahead of `@PRODUCT_REFERENCE` as its razor-thin LED lightbar emerges from warm tunnel shadow into dawn mist.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth side-three-quarter arc revealing rotating forged alloy wheels kicking fine water spray across the wet coastal viaduct.

### H. Audio
Crisp wet tire hiss on rain-slicked asphalt, subtle futuristic electric inverter whisper, and coastal dawn wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid warped spinning wheels, extra headlights, garbled license plate text, or floating car body.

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
