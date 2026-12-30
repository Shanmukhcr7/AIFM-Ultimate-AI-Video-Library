# SE-006: The Magnetic Qi2 Wireless Charging Stand Nightstand Reveal

Category: Smartphone and Electronics Advertisements
Subcategory: Chargers & Desk Tech
Concept ID: SE-006
Target Audience: Apple/Android flagship users and minimalist desk-setup fans aged 20–45
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a calm warm-oak bedside table in soft morning light (`@LOCATION_REFERENCE`), a sleek weighted anodized-space-grey 2-in-1 magnetic Qi2 wireless charging stand (`@PRODUCT_REFERENCE`, holding a dark-screen smartphone cleanly at a 60-degree viewing angle with zero messy cords) is showcased in a smooth orbital move.

## Creative Objective

Highlight weighted machined-metal stability and clutter-free bedside elegance.

## Why This Concept Works

Tech buyers crave clean, cable-free nightstands. Keeping the phone screen dark and the power cord hidden behind the base preserves razor-sharp minimalism.

## Visual Hook

Warm morning window light glides across the weighted chamfered metal base and floating magnetic phone mount.

## Required References

- `@PRODUCT_REFERENCE`: Weighted anodized space-grey aluminum 2-in-1 magnetic Qi2 charging stand holding a dark-screen flagship phone.
- `@LOCATION_REFERENCE`: Minimalist oak nightstand against a soft cream linen-textured wall with zero visible power cords.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist oak nightstand against a soft cream linen-textured wall with zero visible power cords)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Weighted anodized space-grey aluminum 2-in-1 magnetic Qi2 charging stand holding a dark-screen flagship phone)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low-angle 50mm slider pass past the heavy machined aluminum base and angled magnetic neck.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth reveal of the full charging stand resting effortlessly in morning light.

## Main Production Prompt

### A. Video Objective
Highlight weighted machined-metal stability and clutter-free bedside elegance.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Weighted anodized space-grey aluminum 2-in-1 magnetic Qi2 charging stand holding a dark-screen flagship phone.

### D. Environment, Physical Geography & Prop Continuity
Minimalist oak nightstand against a soft cream linen-textured wall with zero visible power cords. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens on a motorized slider, shallow depth of field, 24fps.

### F. Lighting
Soft golden morning window light from camera-left with clean warm wall bounce fill.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low-angle 50mm slider pass past the heavy machined aluminum base and angled magnetic neck.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth reveal of the full charging stand resting effortlessly in morning light.

### H. Audio
Quiet morning bedroom room tone. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid dangling white charging cables, garbled phone screen notifications, stand tipping over, or flickering highlights.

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
