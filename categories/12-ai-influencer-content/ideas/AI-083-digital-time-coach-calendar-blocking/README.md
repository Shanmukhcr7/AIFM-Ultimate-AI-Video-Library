# AI-083: The Digital Time-Management Coach Calendar-Blocking Rule

Category: AI Influencer Content
Subcategory: Productivity & Career Personas
Concept ID: AI-083
Target Audience: Overwhelmed freelancers, managers, and students aged 22–45
Recommended Platform: LinkedIn Video / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI productivity coach (`@PERSON_REFERENCE`) sits at a clean sunlit oak desk (`@LOCATION_REFERENCE`), sharing why endlessly rewriting a 20-item to-do list creates anxiety—and why dragging just 3 non-negotiable blocks onto tomorrow's calendar actually gets work done.

## Creative Objective

Establish calm, high-output coaching authority for `@PERSON_REFERENCE`.

## Why This Concept Works

'To-do lists don't have time attached to them' is a resonant productivity insight. Direct, calm studio delivery keeps the message crisp and shareable.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` counts three clean fingers once while saying: "If your daily to-do list has twenty items and you keep copying eighteen of them onto tomorrow's page, stop writing lists."

## Required References

- `@PERSON_REFERENCE`: Calm, organized 31-year-old productivity coach with clear gaze and friendly smile.
- `@VOICE_REFERENCE`: Clear, encouraging productivity-coach voice sample.
- `@OUTFIT_REFERENCE`: Soft oatmeal-grey knit polo over tailored dark trousers.
- `@LOCATION_REFERENCE`: Sunlit minimalist home office with clean oak desk and soft-focus plaster wall behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Calm, organized 31-year-old productivity coach with clear gaze and friendly smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist home office with clean oak desk and soft-focus plaster wall behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft oatmeal-grey knit polo over tailored dark trousers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot at the oak desk. `@PERSON_REFERENCE` raises three clean fingers lightly once and delivers the 20-item-list hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests their hands calmly on the desk and delivers the calendar-blocking payoff.

## Main Production Prompt

### A. Video Objective
Establish calm, high-output coaching authority for `@PERSON_REFERENCE`.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Calm, organized 31-year-old productivity coach with clear gaze and friendly smile) wearing `@OUTFIT_REFERENCE` (Soft oatmeal-grey knit polo over tailored dark trousers). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist home office with clean oak desk and soft-focus plaster wall behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 office bokeh.

### F. Lighting
Bright morning window daylight from camera-left with soft wall bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot at the oak desk. `@PERSON_REFERENCE` raises three clean fingers lightly once and delivers the 20-item-list hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests their hands calmly on the desk and delivers the calendar-blocking payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your daily to-do list has twenty items and you keep copying eighteen of them onto tomorrow's page, stop writing lists. Give your top three tasks an actual start time on your calendar." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, extra or merged fingers during the 3-count, cluttered desk papers, or lip-sync drift.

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
