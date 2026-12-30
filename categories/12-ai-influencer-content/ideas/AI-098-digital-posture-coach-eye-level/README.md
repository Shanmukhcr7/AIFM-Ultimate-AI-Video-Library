# AI-098: The Digital Posture Coach Laptop-Eye-Level Rule

Category: AI Influencer Content
Subcategory: Wellness & Ergonomics Personas
Concept ID: AI-098
Target Audience: Remote workers and students with neck/shoulder stiffness aged 20–50
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI ergonomics coach (`@PERSON_REFERENCE`) sits upright at a clean oak desk (`@LOCATION_REFERENCE`), placing two fingers lightly along their own chin/jawline to show neutral head alignment while explaining why every inch your head tilts forward adds 10 pounds of strain to your neck.

## Creative Objective

Reinforce `@PERSON_REFERENCE` as a clear, science-backed posture specialist.

## Why This Concept Works

Relatable 'human bowling ball head weight' physics hooks desk workers immediately.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` stands/sits tall and touches their chin lightly once while saying: "Your head weighs eleven pounds—every inch you crane forward toward a low laptop doubles the load on your neck."

## Required References

- `@PERSON_REFERENCE`: Poised, healthy 32-year-old posture specialist with aligned shoulders and warm smile.
- `@VOICE_REFERENCE`: Clear, encouraging wellness-coach voice sample.
- `@OUTFIT_REFERENCE`: Soft navy fitted crew-neck knit top.
- `@LOCATION_REFERENCE`: Bright, tidy oak study desk with clean cream plaster wall behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Poised, healthy 32-year-old posture specialist with aligned shoulders and warm smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, tidy oak study desk with clean cream plaster wall behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft navy fitted crew-neck knit top)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot seated upright at the desk. `@PERSON_REFERENCE` touches their chin lightly once to show neutral alignment and delivers the 11-pound-head hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers their hand with tall open shoulders and delivers the 'stack two books under your laptop' payoff.

## Main Production Prompt

### A. Video Objective
Reinforce `@PERSON_REFERENCE` as a clear, science-backed posture specialist.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Poised, healthy 32-year-old posture specialist with aligned shoulders and warm smile.

### D. Environment, Physical Geography & Prop Continuity
Bright, tidy oak study desk with clean cream plaster wall behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 office bokeh.

### F. Lighting
Bright morning window daylight from camera-left with clean bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot seated upright at the desk. `@PERSON_REFERENCE` touches their chin lightly once to show neutral alignment and delivers the 11-pound-head hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers their hand with tall open shoulders and delivers the 'stack two books under your laptop' payoff.

### H. Audio
"Your head weighs eleven pounds—every inch you crane forward toward a low laptop doubles the load on your neck. Stack two books under your laptop today—instant relief."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, messy desk cables, exaggerated neck jerking, distorted fingers, or lip-sync drift.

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
