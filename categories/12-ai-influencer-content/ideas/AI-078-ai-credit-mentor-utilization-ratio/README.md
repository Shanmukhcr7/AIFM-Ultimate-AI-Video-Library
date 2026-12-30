# AI-078: The AI Credit-Score Mentor Utilization-Ratio Hook

Category: AI Influencer Content
Subcategory: Finance & Career Personas
Concept ID: AI-078
Target Audience: Young adults, renters, and first-time homebuyers aged 20–40
Recommended Platform: TikTok / YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI credit-educator persona (`@PERSON_REFERENCE`) sits at a clean oak desk (`@LOCATION_REFERENCE`), wearing smart-casual navy knitwear (`@OUTFIT_REFERENCE`), explaining why paying your credit card on the due date can still drop your score if your statement closes at 80% utilization.

## Creative Objective

Grow `@PERSON_REFERENCE` as a high-trust personal-credit educator sharing actionable score mechanics.

## Why This Concept Works

'Why my credit score dropped even though I paid on time' confuses millions of young adults. Clear, direct 50mm eye contact builds immediate authority.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` leans slightly forward with a sharp, helpful expression: "Ever pay your credit card in full on the due date and wonder why your credit score still dropped?"

## Required References

- `@PERSON_REFERENCE`: Sharp, trustworthy 32-year-old personal-finance educator with warm, clear gaze.
- `@VOICE_REFERENCE`: Clear, reassuring finance-educator voice sample.
- `@OUTFIT_REFERENCE`: Soft navy crew-neck sweater over a crisp white collared shirt.
- `@LOCATION_REFERENCE`: Bright, tidy minimalist home office with oak desk and soft-focus cream wall behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Sharp, trustworthy 32-year-old personal-finance educator with warm, clear gaze)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, tidy minimalist home office with oak desk and soft-focus cream wall behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft navy crew-neck sweater over a crisp white collared shirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot seated at the oak desk. `@PERSON_REFERENCE` leans slightly forward and delivers the paid-on-time-score-drop hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` raises one finger lightly once and delivers the 'pay before statement closing date' payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a high-trust personal-credit educator sharing actionable score mechanics.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Sharp, trustworthy 32-year-old personal-finance educator with warm, clear gaze) wearing `@OUTFIT_REFERENCE` (Soft navy crew-neck sweater over a crisp white collared shirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, tidy minimalist home office with oak desk and soft-focus cream wall behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 soft office bokeh.

### F. Lighting
Bright morning window daylight from camera-left with clean interior bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot seated at the oak desk. `@PERSON_REFERENCE` leans slightly forward and delivers the paid-on-time-score-drop hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` raises one finger lightly once and delivers the 'pay before statement closing date' payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Ever pay your credit card in full on the due date and wonder why your credit score still dropped? Banks report your balance on the statement closing date—pay it down three days earlier." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, credit cards with readable numbers spawning, distorted fingers, or lip-sync drift.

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
