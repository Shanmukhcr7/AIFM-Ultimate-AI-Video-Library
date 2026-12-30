# SE-065: The Whisper-Quiet Matte Air Purifier Morning Curtain Glow

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home & Wellness Tech
Concept ID: SE-065
Target Audience: Urban apartment dwellers and allergy-conscious buyers aged 24–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing quietly beside sunlit sheer linen curtains (`@LOCATION_REFERENCE`), a cylindrical warm-stone air purifier (`@PRODUCT_REFERENCE`) draws delicate sunlit air currents smoothly across its radial top grille.

## Creative Objective

Visualize quiet clean-air circulation and calm bedroom integration.

## Why This Concept Works

Soft morning sunbeams against swaying sheer linen communicate pure air better than any CADR bar chart.

## Visual Hook

Morning sunbeams illuminate floating dust motes swirling gently toward a calm stone-matte cylinder beside swaying sheer linen curtains.

## Required References

- `@PRODUCT_REFERENCE`: Cylindrical warm-stone matte air purifier (`@PRODUCT_REFERENCE`) with precision radial top grille and soft brushed-aluminum control ring.
- `@LOCATION_REFERENCE`: Sunlit minimalist bedroom oak floor beside sheer white linen curtains (`@LOCATION_REFERENCE`) swaying gently in morning air.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bedroom oak floor beside sheer white linen curtains (`@LOCATION_REFERENCE`) swaying gently in morning air)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cylindrical warm-stone matte air purifier (`@PRODUCT_REFERENCE`) with precision radial top grille and soft brushed-aluminum control ring)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm push-in toward `@PRODUCT_REFERENCE` standing beside sunlit swaying sheer linen curtains on pale oak flooring.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle close angle on the radial top grille and brushed-aluminum ring bathed in peaceful morning light.

## Main Production Prompt

### A. Video Objective
Visualize quiet clean-air circulation and calm bedroom integration.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Cylindrical warm-stone matte air purifier (`@PRODUCT_REFERENCE`) with precision radial top grille and soft brushed-aluminum control ring.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bedroom oak floor beside sheer white linen curtains (`@LOCATION_REFERENCE`) swaying gently in morning air. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at low floor-level angle, 24fps, gentle slow push-in.

### F. Lighting
Warm morning window sunbeams (4700K) backlit through sheer white linen curtains.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm push-in toward `@PRODUCT_REFERENCE` standing beside sunlit swaying sheer linen curtains on pale oak flooring.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle close angle on the radial top grille and brushed-aluminum ring bathed in peaceful morning light.

### H. Audio
Ultra-soft whisper airflow hush and gentle morning breeze against linen. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid noisy swirling dust clouds, blinking neon rings, garbled top touch icons, or crooked cylinder.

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

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
