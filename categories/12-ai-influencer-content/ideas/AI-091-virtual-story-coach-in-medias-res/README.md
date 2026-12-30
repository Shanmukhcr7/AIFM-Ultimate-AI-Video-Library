# AI-091: The Virtual Storytelling Coach Start-In-The-Middle

Category: AI Influencer Content
Subcategory: Creator & Writing Personas
Concept ID: AI-091
Target Audience: Short-form video creators, writers, and YouTubers aged 18–45
Recommended Platform: TikTok / YouTube Shorts / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI storytelling-coach persona (`@PERSON_REFERENCE`) sits in a warm-lit writer's studio (`@LOCATION_REFERENCE`), wearing smart-casual knitwear (`@OUTFIT_REFERENCE`) while breaking down why starting videos with 'Hey guys, welcome back' loses 60% of viewers—and why starting right in the middle of the tension hooks everyone.

## Creative Objective

Establish sharp, high-retention creator-coaching authority for `@PERSON_REFERENCE`.

## Why This Concept Works

Every content creator struggles with the first 2 seconds of retention. Direct, charismatic 50mm delivery makes the pacing lesson immediately memorable.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` leans slightly forward with sharp, energetic storytelling presence: "Every time you start a video with 'Hey guys, so today I wanted to talk about,' sixty percent of viewers already swiped away."

## Required References

- `@PERSON_REFERENCE`: Charismatic, expressive 30-year-old storytelling coach with bright engaging eyes and warm energy.
- `@VOICE_REFERENCE`: Engaging, dynamic storytelling-coach voice sample.
- `@OUTFIT_REFERENCE`: Soft olive-charcoal ribbed knit crewneck sweater.
- `@LOCATION_REFERENCE`: Warm writer's studio with soft-focus wooden bookshelves and a steady warm amber lamp behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Charismatic, expressive 30-year-old storytelling coach with bright engaging eyes and warm energy)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm writer's studio with soft-focus wooden bookshelves and a steady warm amber lamp behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft olive-charcoal ribbed knit crewneck sweater)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the writer's studio. `@PERSON_REFERENCE` leans slightly forward and delivers the 'Hey guys' retention-drop hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` snaps or gestures lightly once open-palm and delivers the 'start in the middle of the action' payoff.

## Main Production Prompt

### A. Video Objective
Establish sharp, high-retention creator-coaching authority for `@PERSON_REFERENCE`.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Charismatic, expressive 30-year-old storytelling coach with bright engaging eyes and warm energy) wearing `@OUTFIT_REFERENCE` (Soft olive-charcoal ribbed knit crewneck sweater). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm writer's studio with soft-focus wooden bookshelves and a steady warm amber lamp behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 studio bokeh.

### F. Lighting
Balanced 5000K key light from camera-left with warm amber studio rim light from behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the writer's studio. `@PERSON_REFERENCE` leans slightly forward and delivers the 'Hey guys' retention-drop hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` snaps or gestures lightly once open-palm and delivers the 'start in the middle of the action' payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Every time you start a video with 'Hey guys, so today I wanted to talk about,' sixty percent of viewers already swiped away. Cut the intro and drop us straight into the middle of the moment." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, messy desk papers, flickering studio lamps, distorted fingers, or lip-sync drift.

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
