# AI-095: The Digital Financial-Planner Emergency-Fund Bucket

Category: AI Influencer Content
Subcategory: Finance & Career Personas
Concept ID: AI-095
Target Audience: Early-career savers and young families aged 21–42
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI financial-planner persona (`@PERSON_REFERENCE`) sits at a calm oak desk (`@LOCATION_REFERENCE`), sharing why keeping your emergency savings in the exact same checking account as your rent and takeout guarantees you'll accidentally spend it.

## Creative Objective

Build trustworthy money-systems authority for `@PERSON_REFERENCE`.

## Why This Concept Works

'Out of sight, out of mind' high-yield savings separation is the #1 beginner saving habit.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` leans slightly forward with composed clarity: "If your emergency savings keeps disappearing on weekend trips and car repairs, stop keeping it in your main checking account."

## Required References

- `@PERSON_REFERENCE`: Composed, approachable 33-year-old financial planner with warm smile and sharp eyes.
- `@VOICE_REFERENCE`: Calm, reassuring financial-planner voice sample.
- `@OUTFIT_REFERENCE`: Soft navy merino crewneck sweater over a crisp white shirt collar.
- `@LOCATION_REFERENCE`: Bright, tidy oak study desk with soft-focus cream plaster wall behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Composed, approachable 33-year-old financial planner with warm smile and sharp eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, tidy oak study desk with soft-focus cream plaster wall behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft navy merino crewneck sweater over a crisp white shirt collar)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot seated at the oak desk. `@PERSON_REFERENCE` leans slightly forward and delivers the checking-account-trap hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly open-palm and delivers the separate-HYSA payoff.

## Main Production Prompt

### A. Video Objective
Build trustworthy money-systems authority for `@PERSON_REFERENCE`.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Composed, approachable 33-year-old financial planner with warm smile and sharp eyes.

### D. Environment, Physical Geography & Prop Continuity
Bright, tidy oak study desk with soft-focus cream plaster wall behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 office bokeh.

### F. Lighting
Bright morning window daylight from camera-left with clean bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot seated at the oak desk. `@PERSON_REFERENCE` leans slightly forward and delivers the checking-account-trap hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly open-palm and delivers the separate-HYSA payoff.

### H. Audio
"If your emergency savings keeps disappearing on weekend trips and car repairs, stop keeping it in your main checking account. Move it to a separate high-yield bank—out of sight."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, cluttered bank papers, distorted fingers, or lip-sync drift.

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
