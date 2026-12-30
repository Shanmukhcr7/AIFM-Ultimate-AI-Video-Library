# AV-008: The Forged Wheel & Carbon-Ceramic Brake Track Pit

Category: Automobile and Vehicle Commercials
Subcategory: Motorsport & Performance Engineering
Concept ID: AV-008
Target Audience: Track-day drivers, supercar fans, and engineering enthusiasts aged 20–50
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Resting motionless in a sunlit racetrack pit lane (`@LOCATION_REFERENCE`), a satin-bronze forged wheel and cross-drilled carbon-ceramic brake assembly (`@PRODUCT_REFERENCE`) is revealed by an ultra-smooth macro slider glide as faint heat shimmer rises.

## Creative Objective

Celebrate raw mechanical brake engineering and forged metallurgy.

## Why This Concept Works

Every track enthusiast obsesses over forged spoke clearance and carbon-ceramic rotor texture.

## Visual Hook

Extreme macro of a cross-drilled carbon-ceramic brake rotor cooling silently in pit lane as sunlight glints off satin-bronze forged spokes.

## Required References

- `@PRODUCT_REFERENCE`: Ultra-light satin-bronze forged Y-spoke wheel (`@PRODUCT_REFERENCE`) framing an oversized cross-drilled carbon-ceramic brake rotor and six-piston acid-lime caliper.
- `@LOCATION_REFERENCE`: Sunlit concrete racetrack pit lane (`@LOCATION_REFERENCE`) with heat shimmer rising gently off dark rubbered asphalt.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/vehicle-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit concrete racetrack pit lane (`@LOCATION_REFERENCE`) with heat shimmer rising gently off dark rubbered asphalt)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-light satin-bronze forged Y-spoke wheel (`@PRODUCT_REFERENCE`) framing an oversized cross-drilled carbon-ceramic brake rotor and six-piston acid-lime caliper)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Extreme 85mm macro sliding smoothly past the tire sidewall onto the satin-bronze forged spokes and acid-lime caliper of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle rack focus through the open spokes onto the cross-drilled carbon-ceramic rotor texture with faint rising pit heat shimmer.

## Main Production Prompt

### A. Video Objective
Celebrate raw mechanical brake engineering and forged metallurgy.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Ultra-light satin-bronze forged Y-spoke wheel (`@PRODUCT_REFERENCE`) framing an oversized cross-drilled carbon-ceramic brake rotor and six-piston acid-lime caliper.

### D. Environment, Physical Geography & Prop Continuity
Sunlit concrete racetrack pit lane (`@LOCATION_REFERENCE`) with heat shimmer rising gently off dark rubbered asphalt. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime on ultra-smooth motorized slider at axle height, 24fps.

### F. Lighting
Low late-afternoon track sunlight (4300K) grazing bronze spokes and woven carbon rotor surface.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Extreme 85mm macro sliding smoothly past the tire sidewall onto the satin-bronze forged spokes and acid-lime caliper of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle rack focus through the open spokes onto the cross-drilled carbon-ceramic rotor texture with faint rising pit heat shimmer.

### H. Audio
Subtle metallic brake-rotor cooling tick-tick sound and quiet distant racetrack wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid warped crooked wheel spokes, melting rubber tire, extra lug nuts, or garbled tire sidewall text.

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
- **Duration:** 10 seconds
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
