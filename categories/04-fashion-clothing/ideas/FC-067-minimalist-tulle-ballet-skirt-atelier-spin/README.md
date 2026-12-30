# FC-067: The Gossamer Espresso Tulle Midi Skirt Studio Spin

Category: Fashion and Clothing Advertisements
Subcategory: Eveningwear & Balletcore
Concept ID: FC-067
Target Audience: Eveningwear & romantic fashion shoppers aged 18–40
Recommended Platform: Instagram Reels / TikTok / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit parquet-floor studio (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` executes one slow, graceful turn wearing a multi-layered espresso silk tulle midi skirt (`@PRODUCT_REFERENCE`), letting the sheer layers float outward cleanly.

## Creative Objective

Showcase weightless French tulle volume and poetic slow-motion fabric decay.

## Why This Concept Works

Slow tulle turns backlit by tall French windows consistently earn massive saves across Pinterest and Reels.

## Visual Hook

Soft afternoon window light turns multi-layered espresso silk tulle into floating golden cloud ripples during one slow balletic turn.

## Required References

- `@PERSON_REFERENCE`: Dancer-model (`@PERSON_REFERENCE`) wearing a sleek black off-shoulder bodysuit and pointed satin flats.
- `@PRODUCT_REFERENCE`: Multi-layered gossamer espresso-tinted French silk tulle midi skirt (`@PRODUCT_REFERENCE`) with grosgrain ribbon waistband.
- `@LOCATION_REFERENCE`: Sunlit Parisian parquet-floor dance & couture studio (`@LOCATION_REFERENCE`) with tall white moldings.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Dancer-model (`@PERSON_REFERENCE`) wearing a sleek black off-shoulder bodysuit and pointed satin flats)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Parisian parquet-floor dance & couture studio (`@LOCATION_REFERENCE`) with tall white moldings)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Multi-layered gossamer espresso-tinted French silk tulle midi skirt (`@PRODUCT_REFERENCE`) with grosgrain ribbon waistband)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm shot as `@PERSON_REFERENCE` stands poised on oak parquet and begins a graceful slow turn.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the multi-layered espresso tulle of `@PRODUCT_REFERENCE` fans smoothly outward and settles gently back down around her ankles.

## Main Production Prompt

### A. Video Objective
Showcase weightless French tulle volume and poetic slow-motion fabric decay.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Dancer-model (`@PERSON_REFERENCE`) wearing a sleek black off-shoulder bodysuit and pointed satin flats wearing/styling Multi-layered gossamer espresso-tinted French silk tulle midi skirt (`@PRODUCT_REFERENCE`) with grosgrain ribbon waistband.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Parisian parquet-floor dance & couture studio (`@LOCATION_REFERENCE`) with tall white moldings. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking slightly backward at waist height, 24fps.

### F. Lighting
Warm 4500K tall-window afternoon sunlight backlighting translucent espresso tulle layers.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm shot as `@PERSON_REFERENCE` stands poised on oak parquet and begins a graceful slow turn.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the multi-layered espresso tulle of `@PRODUCT_REFERENCE` fans smoothly outward and settles gently back down around her ankles.

### H. Audio
Whisper-soft gossamer tulle air swirl, gentle satin shoe pivot on oak parquet, and serene hall tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff neon costume tutu, tangled opaque netting, extra arms, or distorted face.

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

- **Formula:** `[CHARACTER/GARMENT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking garment drape, weave texture, and talent likeness before video generation prevents fabric morphing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Gimbal tracking or smooth motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/garment and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal lookbook variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form editorial fashion & luxury apparel commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
