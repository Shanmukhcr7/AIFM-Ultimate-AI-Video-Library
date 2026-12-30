# SE-001: The Titanium Flagship Smartphone Water-Bead Reveal

Category: Smartphone and Electronics Advertisements
Subcategory: Flagship Smartphones
Concept ID: SE-001
Target Audience: Tech early adopters and mobile photography buyers aged 20–45
Recommended Platform: YouTube / Instagram Reels / Commercial Broadcast (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A sleek brushed-titanium flagship smartphone (`@PRODUCT_REFERENCE`, screen dark/off to avoid UI text garble) rests at a 30-degree angle on wet black slate stone (`@LOCATION_REFERENCE`), as fine misty water droplets bead cleanly off its hydrophobic ceramic-shield glass and triple-camera ring under crisp rim lighting.

## Creative Objective

Showcase IP68 water resistance and aerospace-grade titanium machining in a luxury commercial macro.

## Why This Concept Works

Water droplets beading off dark brushed titanium immediately communicate precision engineering and durability without needing any spoken dialogue.

## Visual Hook

Opening macro glides across a razor-sharp brushed-titanium chamfer and sapphire camera ring beaded with crystal-clear water droplets.

## Required References

- `@PRODUCT_REFERENCE`: Brushed natural-titanium flagship smartphone with matte frosted glass back and triple sapphire camera array (screen dark/off).
- `@LOCATION_REFERENCE`: Minimalist wet dark-basalt slate pedestal inside a controlled dark commercial studio with zero background clutter.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist wet dark-basalt slate pedestal inside a controlled dark commercial studio with zero background clutter)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Brushed natural-titanium flagship smartphone with matte frosted glass back and triple sapphire camera array (screen dark/off))
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Extreme 85mm macro tracking shot gliding smoothly left-to-right across the beaded water droplets on the brushed-titanium edge and triple-lens camera rings.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth pull-back to a clean hero three-quarter silhouette as `@PRODUCT_REFERENCE` sits upright on the dark slate.

## Main Production Prompt

### A. Video Objective
Showcase IP68 water resistance and aerospace-grade titanium machining in a luxury commercial macro.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Brushed natural-titanium flagship smartphone with matte frosted glass back and triple sapphire camera array (screen dark/off).

### D. Environment, Physical Geography & Prop Continuity
Minimalist wet dark-basalt slate pedestal inside a controlled dark commercial studio with zero background clutter. Fixed spatial positions throughout.

### E. Cinematography
85mm macro cinema lens at 24fps, ultra-smooth motorized slider, shallow depth of field.

### F. Lighting
Crisp cool-white overhead strip softbox (key) + sharp rim light tracing the titanium bevels against deep obsidian shadow.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Extreme 85mm macro tracking shot gliding smoothly left-to-right across the beaded water droplets on the brushed-titanium edge and triple-lens camera rings.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth pull-back to a clean hero three-quarter silhouette as `@PRODUCT_REFERENCE` sits upright on the dark slate.

### H. Audio
Subtle crisp studio foley only: delicate water-droplet shimmer and low atmospheric studio room tone. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid distorted camera lens rings, uneven smartphone edges, garbled screen UI text, extra lenses, or CGI plastic textures.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
