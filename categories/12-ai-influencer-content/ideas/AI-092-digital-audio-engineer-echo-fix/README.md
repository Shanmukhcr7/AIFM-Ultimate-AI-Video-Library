# AI-092: The Digital Audio-Engineer Podcast-Room Echo Fix

Category: AI Influencer Content
Subcategory: Audio & Creator Personas
Concept ID: AI-092
Target Audience: Podcasters, YouTubers, and remote presenters aged 20–45
Recommended Platform: YouTube Shorts / TikTok / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI audio-engineer persona (`@PERSON_REFERENCE`) sits in a warm-lit home studio beside a stationary matte-black broadcast microphone (`@PRODUCT_REFERENCE`, positioned below chin-left), sharing why buying a \$400 mic won't fix hollow room echo—while hanging one heavy moving blanket or rug on bare walls fixes 80% of reverb.

## Creative Objective

Establish practical acoustic-engineering authority for `@PERSON_REFERENCE`.

## Why This Concept Works

Every new creator buys an expensive mic and wonders why it still sounds like a bathroom. Keeping the mic below chin-left preserves clear lip-sync.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the desk gently beside `@PRODUCT_REFERENCE` while saying: "Before you spend four hundred dollars on a broadcast microphone, clap your hands in your room—if it echoes, a pricey mic won't save you."

## Required References

- `@PERSON_REFERENCE`: Friendly, sharp 31-year-old audio engineer with neat beard and warm studio gaze.
- `@VOICE_REFERENCE`: Crisp, broadcast-clean audio-engineer voice sample.
- `@PRODUCT_REFERENCE`: Matte-black dynamic broadcast microphone on a rigid desk stand positioned below chin-left.
- `@OUTFIT_REFERENCE`: Soft heather-charcoal zip-up hoodie over a clean black tee.
- `@LOCATION_REFERENCE`: Warm acoustic home studio with soft-focus wool curtains and warm oak desk.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Friendly, sharp 31-year-old audio engineer with neat beard and warm studio gaze)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm acoustic home studio with soft-focus wool curtains and warm oak desk)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black dynamic broadcast microphone on a rigid desk stand positioned below chin-left); `@OUTFIT_REFERENCE` (Soft heather-charcoal zip-up hoodie over a clean black tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the studio. `@PERSON_REFERENCE` taps the desk lightly beside `@PRODUCT_REFERENCE` and delivers the room-clap hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` leans slightly in and delivers the soft-curtains-and-rug payoff.

## Main Production Prompt

### A. Video Objective
Establish practical acoustic-engineering authority for `@PERSON_REFERENCE`.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Friendly, sharp 31-year-old audio engineer with neat beard and warm studio gaze.

### D. Environment, Physical Geography & Prop Continuity
Warm acoustic home studio with soft-focus wool curtains and warm oak desk. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 studio bokeh.

### F. Lighting
Balanced 5000K key light from camera-left with warm amber studio rim light behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the studio. `@PERSON_REFERENCE` taps the desk lightly beside `@PRODUCT_REFERENCE` and delivers the room-clap hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` leans slightly in and delivers the soft-curtains-and-rug payoff.

### H. Audio
"Before you spend four hundred dollars on a broadcast microphone, clap your hands in your room—if it echoes, a pricey mic won't save you. Add curtains, a rug, and pillows first."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, mic blocking the mouth, dangling XLR cords, flickering lights, or lip-sync drift.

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
- **Duration:** 15 seconds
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
