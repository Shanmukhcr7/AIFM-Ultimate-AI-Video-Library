# AI-081: The AI Vocal Coach Diaphragm-Breath Warmup

Category: AI Influencer Content
Subcategory: Music & Voice Personas
Concept ID: AI-081
Target Audience: Singers, podcasters, and voiceover beginners aged 16–45
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI vocal-coach persona (`@PERSON_REFERENCE`) stands in a warm-lit acoustic vocal studio (`@LOCATION_REFERENCE`), placing one open hand gently over their upper abdomen/ribs while explaining why raising your shoulders when inhaling chokes high notes—and how low rib expansion fixes vocal strain.

## Creative Objective

Establish warm, expert vocal-coaching presence for `@PERSON_REFERENCE` with clear breath posture.

## Why This Concept Works

'Stop lifting your shoulders when you breathe to sing' is the #1 vocal lesson beginners share. Clean posture demonstration keeps the frame calm and expressive.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` places one open hand lightly over their lower ribs while saying: "If your throat feels tight and strained every time you hit a chorus, watch your shoulders when you breathe in."

## Required References

- `@PERSON_REFERENCE`: Warm, expressive 28-year-old vocal coach with bright eyes and poised singer posture.
- `@VOICE_REFERENCE`: Resonant, clear vocal-coach voice sample.
- `@OUTFIT_REFERENCE`: Soft rust-terracotta ribbed knit top with clean neckline.
- `@LOCATION_REFERENCE`: Warm acoustic vocal studio with soft-focus wood diffuser panels and warm amber lamp glow behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, expressive 28-year-old vocal coach with bright eyes and poised singer posture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm acoustic vocal studio with soft-focus wood diffuser panels and warm amber lamp glow behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft rust-terracotta ribbed knit top with clean neckline)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the vocal studio. `@PERSON_REFERENCE` places one hand lightly at their lower ribcage and delivers the tight-throat hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` keeps shoulders relaxed and low while delivering the effortless high-note payoff.

## Main Production Prompt

### A. Video Objective
Establish warm, expert vocal-coaching presence for `@PERSON_REFERENCE` with clear breath posture.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, expressive 28-year-old vocal coach with bright eyes and poised singer posture) wearing `@OUTFIT_REFERENCE` (Soft rust-terracotta ribbed knit top with clean neckline). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm acoustic vocal studio with soft-focus wood diffuser panels and warm amber lamp glow behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 studio bokeh.

### F. Lighting
Soft studio key light from camera-left balanced by warm amber rim light from behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the vocal studio. `@PERSON_REFERENCE` places one hand lightly at their lower ribcage and delivers the tight-throat hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` keeps shoulders relaxed and low while delivering the effortless high-note payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your throat feels tight and strained every time you hit a chorus, watch your shoulders when you breathe in. Keep shoulders dropped, expand your lower ribs—instant vocal freedom." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, dangling mic cables, exaggerated chest heaving, distorted fingers, or lip-sync drift.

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
