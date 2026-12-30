# SE-025: The Carbon & Curved Glass Spatial Headset Studio Orbit

Category: Smartphone and Electronics Advertisements
Subcategory: Spatial Computing & XR
Concept ID: SE-025
Target Audience: Early adopters, 3D developers, and tech enthusiasts aged 22–45
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Mounted on a clean minimalist plinth (`@LOCATION_REFERENCE`), a curved-glass spatial headset (`@PRODUCT_REFERENCE`) is revealed via an ultra-smooth 180-degree orbital camera sweep as crisp studio strip lights trace its aluminum and knit contours.

## Creative Objective

Elevate XR hardware to luxury industrial design on par with flagship cameras and watches.

## Why This Concept Works

Automotive-style specular light sweeps over curved glass immediately communicate premium build and optical clarity.

## Visual Hook

A sweeping studio rim light glides across the seamless curved smoked-glass visor like a luxury automotive silhouette.

## Required References

- `@PRODUCT_REFERENCE`: Sculpted spatial computing headset (`@PRODUCT_REFERENCE`) with curved dark smoked-glass front visor, woven heather-grey knit strap, and machined aluminum frame.
- `@LOCATION_REFERENCE`: Minimalist brushed-concrete plinth inside a softly lit dark architectural studio (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist brushed-concrete plinth inside a softly lit dark architectural studio (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted spatial computing headset (`@PRODUCT_REFERENCE`) with curved dark smoked-glass front visor, woven heather-grey knit strap, and machined aluminum frame)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth motorized orbital arc starting from profile view of the woven knit strap and aluminum arm, gliding cleanly toward the curved smoked-glass front visor of `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, settling into a commanding three-quarter front hero frame as a crisp overhead light reflection sweeps cleanly across the glass.

## Main Production Prompt

### A. Video Objective
Elevate XR hardware to luxury industrial design on par with flagship cameras and watches.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Sculpted spatial computing headset (`@PRODUCT_REFERENCE`) with curved dark smoked-glass front visor, woven heather-grey knit strap, and machined aluminum frame.

### D. Environment, Physical Geography & Prop Continuity
Minimalist brushed-concrete plinth inside a softly lit dark architectural studio (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema prime on motorized orbital arm, 24fps, silky continuous arc.

### F. Lighting
Overhead curved diffusion strip (5600K) tracing the smoked-glass visor + soft warm rear rim separating the knit headband.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth motorized orbital arc starting from profile view of the woven knit strap and aluminum arm, gliding cleanly toward the curved smoked-glass front visor of `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, settling into a commanding three-quarter front hero frame as a crisp overhead light reflection sweeps cleanly across the glass.

### H. Audio
Clean low architectural room tone with subtle airy mechanical camera-arm hush. No music, no voiceover.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid warped visor reflections, melted knit strap texture, extra temple arms, or floating headset.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
