# SE-024: The Waterproof Cylindrical Speaker Riverbank Water-Ripple

Category: Smartphone and Electronics Advertisements
Subcategory: Audio & Speakers
Concept ID: SE-024
Target Audience: Outdoor travelers, campers, and music lovers aged 18–40
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Resting on a smooth wet river stone beside shallow stream water (`@LOCATION_REFERENCE`), a rugged cylindrical speaker (`@PRODUCT_REFERENCE`) pulses gently with deep low-end bass vibrations that create delicate water ripples nearby.

## Creative Objective

Visualize powerful outdoor bass performance and waterproof ruggedness without any graphics.

## Why This Concept Works

Physical water ripples reacting to a passive radiator give viewers immediate visceral proof of bass power.

## Visual Hook

Visible micro-vibrations in the speaker's bronze passive radiator send crisp concentric ripples through surrounding shallow stream water.

## Required References

- `@PRODUCT_REFERENCE`: Cylindrical woven-mesh charcoal waterproof Bluetooth speaker (`@PRODUCT_REFERENCE`) with anodized bronze passive radiator end-cap.
- `@LOCATION_REFERENCE`: Smooth flat river boulder at the edge of a crystal-clear mountain stream (`@LOCATION_REFERENCE`) in golden late-afternoon light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Smooth flat river boulder at the edge of a crystal-clear mountain stream (`@LOCATION_REFERENCE`) in golden late-afternoon light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cylindrical woven-mesh charcoal waterproof Bluetooth speaker (`@PRODUCT_REFERENCE`) with anodized bronze passive radiator end-cap)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low water-level 50mm push-in toward `@PRODUCT_REFERENCE` perched on the wet river stone as light stream mist and gentle water ripples shimmer around the base.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, close-up side angle on the bronze passive radiator vibrating subtly in sync with clean concentric ripples across the shallow puddle.

## Main Production Prompt

### A. Video Objective
Visualize powerful outdoor bass performance and waterproof ruggedness without any graphics.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Cylindrical woven-mesh charcoal waterproof Bluetooth speaker (`@PRODUCT_REFERENCE`) with anodized bronze passive radiator end-cap.

### D. Environment, Physical Geography & Prop Continuity
Smooth flat river boulder at the edge of a crystal-clear mountain stream (`@LOCATION_REFERENCE`) in golden late-afternoon light. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at low water-level perspective, 24fps, subtle slow dolly push.

### F. Lighting
Warm golden-hour sunlight (4200K) catching bronze end-cap sheen and sparkling shallow stream water.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low water-level 50mm push-in toward `@PRODUCT_REFERENCE` perched on the wet river stone as light stream mist and gentle water ripples shimmer around the base.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, close-up side angle on the bronze passive radiator vibrating subtly in sync with clean concentric ripples across the shallow puddle.

### H. Audio
Natural mountain stream water flow blended with clean, deep resonant sub-bass pulse foley. No vocals.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid melting speaker mesh, floating speaker off stone, unnatural water waves, or distorted bronze cap.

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
- **Duration:** 10 seconds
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
