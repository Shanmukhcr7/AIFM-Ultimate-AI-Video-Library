# SE-070: The 45g Magnesium Esports Mouse Micro-Glide Sweep

Category: Smartphone and Electronics Advertisements
Subcategory: Gaming Hardware
Concept ID: SE-070
Target Audience: Competitive FPS gamers and esports enthusiasts aged 16–35
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Across a fine-weave cordura desk mat (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lifts and glides a sculpted 45g magnesium wireless mouse (`@PRODUCT_REFERENCE`) in crisp controlled micro-flicks under cool rim light.

## Creative Objective

Communicate featherweight 45g agility and zero-drag PTFE skate precision.

## Why This Concept Works

Pure matte magnesium silhouette under sharp rim lighting outperforms dated neon-rainbow gaming ads.

## Visual Hook

Fingertips flick an ultra-light 45g magnesium wireless mouse across a woven desk mat with effortless air-like inertia.

## Required References

- `@PERSON_REFERENCE`: Esports player's hand (`@PERSON_REFERENCE`) wearing a clean black athletic compression sleeve.
- `@PRODUCT_REFERENCE`: Sculpted 45g matte-obsidian magnesium-alloy wireless gaming mouse (`@PRODUCT_REFERENCE`) with crisp PTFE skates and zero RGB clutter.
- `@LOCATION_REFERENCE`: Minimalist woven-cordura matte-black desk mat (`@LOCATION_REFERENCE`) inside a dark precision gaming studio.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Esports player's hand (`@PERSON_REFERENCE`) wearing a clean black athletic compression sleeve)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist woven-cordura matte-black desk mat (`@LOCATION_REFERENCE`) inside a dark precision gaming studio)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted 45g matte-obsidian magnesium-alloy wireless gaming mouse (`@PRODUCT_REFERENCE`) with crisp PTFE skates and zero RGB clutter)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low desk-level 85mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` slightly by two fingertips, showing its featherweight magnesium shell.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sets `@PRODUCT_REFERENCE` down onto the cordura mat and executes one crisp smooth tracking glide to a dead stop.

## Main Production Prompt

### A. Video Objective
Communicate featherweight 45g agility and zero-drag PTFE skate precision.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Esports player's hand (`@PERSON_REFERENCE`) wearing a clean black athletic compression sleeve interacting naturally with Sculpted 45g matte-obsidian magnesium-alloy wireless gaming mouse (`@PRODUCT_REFERENCE`) with crisp PTFE skates and zero RGB clutter.

### D. Environment, Physical Geography & Prop Continuity
Minimalist woven-cordura matte-black desk mat (`@LOCATION_REFERENCE`) inside a dark precision gaming studio. Fixed spatial positions throughout.

### E. Cinematography
85mm low desk-level slider tracking the mouse skates at 24fps.

### F. Lighting
Cool crisp overhead strip key (5800K) + subtle warm amber rear desk rim separating the mouse curve.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low desk-level 85mm close-up as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` slightly by two fingertips, showing its featherweight magnesium shell.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` sets `@PRODUCT_REFERENCE` down onto the cordura mat and executes one crisp smooth tracking glide to a dead stop.

### H. Audio
Silky low-friction PTFE skate glide across fine cordura weave and crisp tactile micro-switch click. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled RGB rainbow stripes, extra mouse buttons, distorted hand posture, or floating mouse.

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
