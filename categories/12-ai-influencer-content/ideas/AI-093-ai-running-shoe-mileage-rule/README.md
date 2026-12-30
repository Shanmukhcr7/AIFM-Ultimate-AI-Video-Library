# AI-093: The AI Running-Shoe Specialist Foam-Mileage Rule

Category: AI Influencer Content
Subcategory: Fitness & Running Personas
Concept ID: AI-093
Target Audience: Daily runners and 5K/half-marathon trainees aged 20–50
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI running-gear specialist (`@PERSON_REFERENCE`) stands in a bright entryway holding a single clean white-and-coral cushioned running shoe (`@PRODUCT_REFERENCE`, laces tucked neatly) in side profile at chest-right, explaining why dead midsole foam causes shin splints long before the outsole rubber looks worn out.

## Creative Objective

Build trustworthy running-gear authority for `@PERSON_REFERENCE`.

## Why This Concept Works

Runners keep shoes until the tread is bald, unaware midsole foam dies around 350 miles. Side-profile shoe hold keeps geometry crisp.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` presses one thumb gently into the thick white foam midsole of `@PRODUCT_REFERENCE` once while saying: "If your shins suddenly ache on easy runs, check the miles on your running shoes—not just the bottom tread."

## Required References

- `@PERSON_REFERENCE`: Athletic, approachable 29-year-old running specialist with neat hair and bright smile.
- `@VOICE_REFERENCE`: Energetic, helpful running-specialist voice sample.
- `@PRODUCT_REFERENCE`: Single clean white-and-coral max-cushion running shoe with neatly tucked laces held in side profile.
- `@OUTFIT_REFERENCE`: Soft slate-blue technical running half-zip pullover.
- `@LOCATION_REFERENCE`: Bright, tidy apartment entryway with clean plaster wall and morning daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Athletic, approachable 29-year-old running specialist with neat hair and bright smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, tidy apartment entryway with clean plaster wall and morning daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Single clean white-and-coral max-cushion running shoe with neatly tucked laces held in side profile); `@OUTFIT_REFERENCE` (Soft slate-blue technical running half-zip pullover)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the entryway. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in side profile at chest-right, pressing the foam midsole lightly once while delivering the shin-splints hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the shoe steady and delivers the 350-mile-replacement payoff.

## Main Production Prompt

### A. Video Objective
Build trustworthy running-gear authority for `@PERSON_REFERENCE`.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Athletic, approachable 29-year-old running specialist with neat hair and bright smile.

### D. Environment, Physical Geography & Prop Continuity
Bright, tidy apartment entryway with clean plaster wall and morning daylight. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 entryway bokeh.

### F. Lighting
Bright morning window daylight from camera-left with clean wall bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the entryway. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in side profile at chest-right, pressing the foam midsole lightly once while delivering the shin-splints hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the shoe steady and delivers the 350-mile-replacement payoff.

### H. Audio
"If your shins suddenly ache on easy runs, check the miles on your running shoes—not just the bottom tread. Midsole foam goes flat around 350 miles."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, dangling untied shoelaces, shoe sole warping, distorted fingers, or lip-sync drift.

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
