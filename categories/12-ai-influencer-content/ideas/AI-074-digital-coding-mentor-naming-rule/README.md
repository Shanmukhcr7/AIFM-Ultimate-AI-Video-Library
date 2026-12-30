# AI-074: The Digital Coding Mentor Clean-Function Naming Rule

Category: AI Influencer Content
Subcategory: Tech & Developer Personas
Concept ID: AI-074
Target Audience: Junior software engineers, CS students, and bootcamp grads aged 18–35
Recommended Platform: YouTube Shorts / TikTok / LinkedIn Video (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI software-engineering mentor (`@PERSON_REFERENCE`) sits at a clean dark-oak developer desk (`@LOCATION_REFERENCE`, zero tiny unreadable IDE code lines behind), wearing smart-casual tech knitwear (`@OUTFIT_REFERENCE`) while sharing a sharp senior-engineer code-review rule ('stop naming functions handleData—name the exact verb and outcome').

## Creative Objective

Establish sharp senior-engineer mentorship authority for `@PERSON_REFERENCE` without blurry monitor code.

## Why This Concept Works

Junior devs save practical code-review habits constantly. Keeping monitors out of frame avoids garbled syntax text while keeping focus on the mentor's clear explanation.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` leans slightly forward over the desk with a knowing developer smile: "If your pull requests keep getting nitpicked in code review, stop naming functions 'processData' or 'handleStuff'."

## Required References

- `@PERSON_REFERENCE`: Friendly, sharp 31-year-old senior software engineer with neat beard and warm mentor gaze.
- `@VOICE_REFERENCE`: Clear, relatable tech-mentor voice sample.
- `@OUTFIT_REFERENCE`: Soft charcoal merino crewneck sweater over a light chambray collar.
- `@LOCATION_REFERENCE`: Clean modern developer home office with dark oak desk and soft-focus acoustic wall panels behind (no glowing code monitors).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Friendly, sharp 31-year-old senior software engineer with neat beard and warm mentor gaze)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean modern developer home office with dark oak desk and soft-focus acoustic wall panels behind (no glowing code monitors))
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft charcoal merino crewneck sweater over a light chambray collar)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot seated at the desk. `@PERSON_REFERENCE` leans slightly forward and delivers the 'processData' code-review hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly once open-palm and delivers the 'Verb + Noun' naming payoff.

## Main Production Prompt

### A. Video Objective
Establish sharp senior-engineer mentorship authority for `@PERSON_REFERENCE` without blurry monitor code.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Friendly, sharp 31-year-old senior software engineer with neat beard and warm mentor gaze) wearing `@OUTFIT_REFERENCE` (Soft charcoal merino crewneck sweater over a light chambray collar). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Clean modern developer home office with dark oak desk and soft-focus acoustic wall panels behind (no glowing code monitors). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 studio bokeh.

### F. Lighting
Balanced 5000K studio key light from camera-left with subtle warm-amber desk bias light from behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot seated at the desk. `@PERSON_REFERENCE` leans slightly forward and delivers the 'processData' code-review hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly once open-palm and delivers the 'Verb + Noun' naming payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your pull requests keep getting nitpicked in code review, stop naming functions 'processData' or 'handleStuff'. Name the exact verb and outcome—your future self will thank you." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, glowing monitors with garbled code text, dangling USB cables, distorted fingers, or lip-sync drift.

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
