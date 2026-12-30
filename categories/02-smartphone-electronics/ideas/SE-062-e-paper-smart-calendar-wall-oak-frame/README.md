# SE-062: The Oak-Framed Color E-Paper Wall Display Kitchen

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home & Calm Tech
Concept ID: SE-062
Target Audience: Families, minimalists, and design-conscious homeowners aged 28–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly past a sunlit kitchen plaster wall (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps the oak edge of a zero-wire color E-Paper frame (`@PRODUCT_REFERENCE`), admiring its completely glare-free paper texture.

## Creative Objective

Show zero-glare, zero-cord calm home technology disguised as framed art.

## Why This Concept Works

Cordless framed E-Paper eliminates wall cable clutter and backlit screen fatigue in shared living spaces.

## Visual Hook

Morning sunlight sweeps across a framed E-Paper wall display that looks indistinguishable from fine matte archival art paper.

## Required References

- `@PERSON_REFERENCE`: Homeowner (`@PERSON_REFERENCE`) wearing a soft terracotta linen apron over a cream tee.
- `@PRODUCT_REFERENCE`: Picture-frame-style white-oak bezel color E-Paper wall display (`@PRODUCT_REFERENCE`) with matte paper-like surface (showing clean muted abstract botanical color blocks with zero garbled text).
- `@LOCATION_REFERENCE`: Sunlit minimalist kitchen plaster wall (`@LOCATION_REFERENCE`) above a small oak sideboard with ceramic bowl.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Homeowner (`@PERSON_REFERENCE`) wearing a soft terracotta linen apron over a cream tee)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist kitchen plaster wall (`@LOCATION_REFERENCE`) above a small oak sideboard with ceramic bowl)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Picture-frame-style white-oak bezel color E-Paper wall display (`@PRODUCT_REFERENCE`) with matte paper-like surface (showing clean muted abstract botanical color blocks with zero garbled text))
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm lateral glide across `@PRODUCT_REFERENCE` hanging flush on the sunlit plaster wall with zero visible power cords.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` enters gently from left, taps the oak bezel edge lightly once, and walks calmly out of frame.

## Main Production Prompt

### A. Video Objective
Show zero-glare, zero-cord calm home technology disguised as framed art.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Homeowner (`@PERSON_REFERENCE`) wearing a soft terracotta linen apron over a cream tee interacting naturally with Picture-frame-style white-oak bezel color E-Paper wall display (`@PRODUCT_REFERENCE`) with matte paper-like surface (showing clean muted abstract botanical color blocks with zero garbled text).

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist kitchen plaster wall (`@LOCATION_REFERENCE`) above a small oak sideboard with ceramic bowl. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on gentle lateral slider, 24fps, warm morning pacing.

### F. Lighting
Bright natural side sunlight (4800K) grazing plaster and matte paper texture with zero glass reflection.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm lateral glide across `@PRODUCT_REFERENCE` hanging flush on the sunlit plaster wall with zero visible power cords.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` enters gently from left, taps the oak bezel edge lightly once, and walks calmly out of frame.

### H. Audio
Soft wooden frame tap, gentle footsteps, and peaceful morning kitchen ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid glossy glass mirror reflections, visible black power cords, garbled tiny calendar text, or shifting oak frame.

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
