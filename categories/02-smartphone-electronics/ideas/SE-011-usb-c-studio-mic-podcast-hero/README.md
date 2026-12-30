# SE-011: The Studio Condenser USB-C Microphone Podcast-Desk Hero

Category: Smartphone and Electronics Advertisements
Subcategory: Audio & Creator Gear
Concept ID: SE-011
Target Audience: Podcasters, streamers, and voiceover creators aged 18–48
Recommended Platform: YouTube Shorts / TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing solidly on a warm walnut studio desk (`@LOCATION_REFERENCE`), a sleek matte-obsidian cylindrical USB-C podcast microphone on a weighted desk base (`@PRODUCT_REFERENCE`, cord hidden neatly behind) is revealed as warm amber rim light catches its fine perforated metal grille.

## Creative Objective

Showcase broadcast-grade metal grille craftsmanship and plug-and-play desktop simplicity.

## Why This Concept Works

Warm amber studio rim light over dark perforated microphone mesh is the gold standard for creator-gear hero shots.

## Visual Hook

Slow vertical macro rise up the matte-obsidian body into the fine illuminated metal mesh capsule.

## Required References

- `@PRODUCT_REFERENCE`: Matte-obsidian cylindrical USB-C studio microphone with fine perforated metal grille and weighted desktop stand.
- `@LOCATION_REFERENCE`: Warm walnut studio desk against soft-focus charcoal acoustic paneling with subtle warm amber bias glow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut studio desk against soft-focus charcoal acoustic paneling with subtle warm amber bias glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-obsidian cylindrical USB-C studio microphone with fine perforated metal grille and weighted desktop stand)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth vertical pedestal rise along the matte cylindrical barrel and gain knob up to the fine metal grille.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle arc to a clean hero three-quarter silhouette centered in the warm studio.

## Main Production Prompt

### A. Video Objective
Showcase broadcast-grade metal grille craftsmanship and plug-and-play desktop simplicity.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Matte-obsidian cylindrical USB-C studio microphone with fine perforated metal grille and weighted desktop stand.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut studio desk against soft-focus charcoal acoustic paneling with subtle warm amber bias glow. Fixed spatial positions throughout.

### E. Cinematography
85mm macro cinema lens on a motorized vertical/arc rig, 24fps.

### F. Lighting
Balanced 5000K studio key light from camera-left with warm 2700K amber rim light glowing across the metal grille.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth vertical pedestal rise along the matte cylindrical barrel and gain knob up to the fine metal grille.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, subtle arc to a clean hero three-quarter silhouette centered in the warm studio.

### H. Audio
Deep quiet broadcast-booth room tone. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid moiré flickering on the fine mesh grille, dangling USB cables, crooked desktop stand, or harsh lens flares.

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
