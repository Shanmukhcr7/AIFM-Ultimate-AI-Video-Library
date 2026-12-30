# AI-055: The AI Negotiation Coach Salary-Offer Silence Rule

Category: AI Influencer Content
Subcategory: Finance & Career Personas
Concept ID: AI-055
Target Audience: Job candidates, tech professionals, and career climbers aged 23–45
Recommended Platform: LinkedIn Video / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI negotiation-coach persona (`@PERSON_REFERENCE`) sits in a crisp modern glass-and-oak office (`@LOCATION_REFERENCE`), wearing a sharp tailored charcoal blazer (`@OUTFIT_REFERENCE`), teaching the high-stakes '5-second silence rule' after hearing a verbal job offer.

## Creative Objective

Establish commanding executive-coach authority for `@PERSON_REFERENCE` across LinkedIn and Shorts.

## Why This Concept Works

Salary negotiation scripts are among the highest-saved career videos. Clean, composed posture and a deliberate 1-second silent pause on camera demonstrate the tactic live.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` leans slightly forward with composed executive poise while saying: "The second a recruiter gives you a salary number on the phone, never say 'that sounds great'—do this instead."

## Required References

- `@PERSON_REFERENCE`: Composed, authoritative 34-year-old executive negotiation coach with sharp gaze and neat grooming.
- `@VOICE_REFERENCE`: Calm, commanding executive-coach voice sample.
- `@OUTFIT_REFERENCE`: Tailored charcoal wool blazer over a crisp black fine-knit shell top.
- `@LOCATION_REFERENCE`: Modern minimalist executive office with soft-focus frosted glass partition and warm oak desk edge.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Composed, authoritative 34-year-old executive negotiation coach with sharp gaze and neat grooming)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Modern minimalist executive office with soft-focus frosted glass partition and warm oak desk edge)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Tailored charcoal wool blazer over a crisp black fine-knit shell top)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot at the office desk. `@PERSON_REFERENCE` leans slightly forward with composed poise and delivers the verbal-offer hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` demonstrates a calm 1-second silent nod and delivers the exact counter-script.

## Main Production Prompt

### A. Video Objective
Establish commanding executive-coach authority for `@PERSON_REFERENCE` across LinkedIn and Shorts.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Composed, authoritative 34-year-old executive negotiation coach with sharp gaze and neat grooming) wearing `@OUTFIT_REFERENCE` (Tailored charcoal wool blazer over a crisp black fine-knit shell top). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Modern minimalist executive office with soft-focus frosted glass partition and warm oak desk edge. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 shallow depth of field.

### F. Lighting
Soft natural daylight from a tall office window at camera-left with clean interior bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot at the office desk. `@PERSON_REFERENCE` leans slightly forward with composed poise and delivers the verbal-offer hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` demonstrates a calm 1-second silent nod and delivers the exact counter-script.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "The second a recruiter gives you a salary number on the phone, never say 'that sounds great'—do this instead. Pause for five seconds, thank them, and ask for twenty-four hours to review." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, coworkers walking behind the glass, blazer lapels warping, distorted fingers, or lip-sync drift.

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
