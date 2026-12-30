# AI-090: The AI Pastry Chef Cold-Butter Pie-Crust Secret

Category: AI Influencer Content
Subcategory: Culinary & Baking Personas
Concept ID: AI-090
Target Audience: Home bakers and holiday pie makers aged 22–58
Recommended Platform: Instagram Reels / TikTok / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI pastry-chef persona (`@PERSON_REFERENCE`) stands behind a cool marble kitchen counter beside a clean, dry stainless pastry blender/cutter (`@PRODUCT_REFERENCE`, resting flat on the marble at lower-right), explaining why warm hands ruin flaky pie crust—and why freezing your butter for 15 minutes creates bakery layers.

## Creative Objective

Establish expert, approachable baking authority for `@PERSON_REFERENCE` with clean marble-counter aesthetics.

## Why This Concept Works

'Why your homemade pie crust turns tough instead of flaky' is a massive baking-season save magnet. Keeping the counter clean and flour-dust-free prevents floating-particle shimmer.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the marble counter lightly beside `@PRODUCT_REFERENCE` while saying: "If your homemade pie crust comes out tough like cardboard instead of light and flaky, your butter is too warm."

## Required References

- `@PERSON_REFERENCE`: Warm, skilled 29-year-old pastry chef with neat tied-back hair and welcoming smile.
- `@VOICE_REFERENCE`: Warm, clear pastry-chef voice sample.
- `@PRODUCT_REFERENCE`: Clean brushed-stainless-steel pastry cutter resting flat and stationary on a cool white marble counter
- `@OUTFIT_REFERENCE`: Crisp white chef's apron over a soft navy long-sleeve shirt.
- `@LOCATION_REFERENCE`: Bright, tidy pastry kitchen with white marble counter and soft-focus pale tile behind (zero flour clouds).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, skilled 29-year-old pastry chef with neat tied-back hair and welcoming smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, tidy pastry kitchen with white marble counter and soft-focus pale tile behind (zero flour clouds))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clean brushed-stainless-steel pastry cutter resting flat and stationary on a cool white marble counter); `@OUTFIT_REFERENCE` (Crisp white chef's apron over a soft navy long-sleeve shirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot behind the marble counter. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the marble lightly once and delivers the tough-crust hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the 15-minute-freezer-butter payoff.

## Main Production Prompt

### A. Video Objective
Establish expert, approachable baking authority for `@PERSON_REFERENCE` with clean marble-counter aesthetics.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, skilled 29-year-old pastry chef with neat tied-back hair and welcoming smile) wearing `@OUTFIT_REFERENCE` (Crisp white chef's apron over a soft navy long-sleeve shirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, tidy pastry kitchen with white marble counter and soft-focus pale tile behind (zero flour clouds). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod angled slightly across the marble.

### F. Lighting
Bright morning window daylight from camera-left highlighting the cool marble and stainless steel.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot behind the marble counter. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the marble lightly once and delivers the tough-crust hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the 15-minute-freezer-butter payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your homemade pie crust comes out tough like cardboard instead of light and flaky, your butter is too warm. Freeze your butter for fifteen minutes and grate it straight in." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, floating flour dust clouds, melting butter smears, distorted fingers, or lip-sync drift.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with `@PERSON_REFERENCE`, `@OUTFIT_REFERENCE`, and `@LOCATION_REFERENCE`.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with face/subject binding to `@PERSON_REFERENCE`.

## How to Generate

1. Generate `@PERSON_REFERENCE` using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [ACTING TACTIC] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking character and location plates before video generation prevents identity drift and background warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15s (2 x 7.5–8s scenes)
- **Camera Motion:** Locked tripod
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` across weekly episodes for instant audience recognition.
- Add clean captions in post-production without burning text into the AI video.

## Research References

- Observed Format: Educational creator & niche-authority short-form reels on TikTok, Instagram Reels, and YouTube Shorts (Researched 2026-12-30; original concept adapted for `@PERSON_REFERENCE`).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
