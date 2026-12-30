# AI-086: The Digital Sleep-Environment Host 65-Degree Room Rule

Category: AI Influencer Content
Subcategory: Sleep & Wellness Personas
Concept ID: AI-086
Target Audience: Restless sleepers and hot sleepers aged 22–55
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI sleep-science host (`@PERSON_REFERENCE`) sits in a calm, airy morning bedroom (`@LOCATION_REFERENCE`), wearing breathable cotton loungewear (`@OUTFIT_REFERENCE`) while sharing why setting your bedroom thermostat to 65°F (18°C) drops core body temperature for deeper REM sleep.

## Creative Objective

Reinforce `@PERSON_REFERENCE` as a practical sleep-optimization educator.

## Why This Concept Works

'Why you wake up at 3 AM sweating' hooks hot sleepers instantly. Clean, bright morning bedroom light keeps skin tones crisp and authentic.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` leans slightly forward on the bed edge with a knowing smile: "If you keep waking up wide awake at three in the morning, check your bedroom thermostat before blaming stress."

## Required References

- `@PERSON_REFERENCE`: Rested, warm 30-year-old sleep-wellness educator with calm expression and clear eyes.
- `@VOICE_REFERENCE`: Calm, reassuring wellness-host voice sample.
- `@OUTFIT_REFERENCE`: Soft breathable heather-blue cotton loungewear henley.
- `@LOCATION_REFERENCE`: Calm, airy minimalist bedroom with crisp white linen bedding and neutral headboard behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Rested, warm 30-year-old sleep-wellness educator with calm expression and clear eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Calm, airy minimalist bedroom with crisp white linen bedding and neutral headboard behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft breathable heather-blue cotton loungewear henley)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot seated in the bedroom. `@PERSON_REFERENCE` leans slightly forward and delivers the 3-AM-wake-up hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` speaks calmly and delivers the 65-degree-core-temp payoff.

## Main Production Prompt

### A. Video Objective
Reinforce `@PERSON_REFERENCE` as a practical sleep-optimization educator.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Rested, warm 30-year-old sleep-wellness educator with calm expression and clear eyes) wearing `@OUTFIT_REFERENCE` (Soft breathable heather-blue cotton loungewear henley). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Calm, airy minimalist bedroom with crisp white linen bedding and neutral headboard behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 bedroom bokeh.

### F. Lighting
Soft diffused morning daylight from sheer curtains at camera-left.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot seated in the bedroom. `@PERSON_REFERENCE` leans slightly forward and delivers the 3-AM-wake-up hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` speaks calmly and delivers the 65-degree-core-temp payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If you keep waking up wide awake at three in the morning, check your bedroom thermostat before blaming stress. Your core temperature needs to drop—aim for 65 degrees." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, messy tangled bedsheets, glowing digital thermostat numbers flickering, or lip-sync drift.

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
