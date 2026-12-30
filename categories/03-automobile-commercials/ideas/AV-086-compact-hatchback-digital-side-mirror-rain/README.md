# AV-086: The Aerodynamic Camera-Wing Side Mirror Rain Clarity

Category: Automobile and Vehicle Commercials
Subcategory: EV Aerodynamics & Camera Tech
Concept ID: AV-086
Target Audience: Tech-forward EV buyers and aerodynamic design enthusiasts aged 24–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Cruising smoothly along a rainy highway (`@LOCATION_REFERENCE`), a razor-thin aerodynamic digital camera-wing mirror (`@PRODUCT_REFERENCE`) on a pearl-silver EV door sheds fast-moving raindrops cleanly while keeping its heated recessed optic spotless.

## Creative Objective

Highlight wind-cheating digital mirror aero and all-weather optical clarity.

## Why This Concept Works

Watching rain streak past a tiny wing-blade housing proves aerodynamic purpose visually.

## Visual Hook

Extreme macro of a razor-thin digital camera-wing mirror slicing cleanly through highway rain with a dry, crystal-clear heated lens.

## Required References

- `@PRODUCT_REFERENCE`: Blade-thin sculpted pearl-silver aerodynamic digital camera-wing side mirror (`@PRODUCT_REFERENCE`) with recessed heated hydrophobic wide-angle lens.
- `@LOCATION_REFERENCE`: Steady afternoon highway rain shower (`@LOCATION_REFERENCE`) with wet blurred green hillside rushing cleanly past.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (vehicle/engineering-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Steady afternoon highway rain shower (`@LOCATION_REFERENCE`) with wet blurred green hillside rushing cleanly past)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Blade-thin sculpted pearl-silver aerodynamic digital camera-wing side mirror (`@PRODUCT_REFERENCE`) with recessed heated hydrophobic wide-angle lens)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of `@PRODUCT_REFERENCE` slicing smoothly through steady highway rain as water beads streak horizontally off its blade tip.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera shift reveals the recessed wide-angle glass lens completely clear and droplet-free.

## Main Production Prompt

### A. Video Objective
Highlight wind-cheating digital mirror aero and all-weather optical clarity.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Blade-thin sculpted pearl-silver aerodynamic digital camera-wing side mirror (`@PRODUCT_REFERENCE`) with recessed heated hydrophobic wide-angle lens.

### D. Environment, Physical Geography & Prop Continuity
Steady afternoon highway rain shower (`@LOCATION_REFERENCE`) with wet blurred green hillside rushing cleanly past. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime mounted outside the A-pillar aimed smoothly back at the camera wing, 24fps.

### F. Lighting
Cool overcast rainy highway daylight (6000K) catching streaking water beads on pearl-silver paint.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of `@PRODUCT_REFERENCE` slicing smoothly through steady highway rain as water beads streak horizontally off its blade tip.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle camera shift reveals the recessed wide-angle glass lens completely clear and droplet-free.

### H. Audio
Clean aerodynamic rain-wind whisper over sculpted aluminum and muted wet highway hum. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant clunky traditional glass mirror, fogged cloudy camera lens, garbled warning icons, or shaky mount.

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
