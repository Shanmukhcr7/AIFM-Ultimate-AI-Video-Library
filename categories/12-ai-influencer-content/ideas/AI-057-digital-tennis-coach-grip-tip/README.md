# AI-057: The Digital Tennis Coach Continental-Grip Serve Tip

Category: AI Influencer Content
Subcategory: Fitness & Sports Personas
Concept ID: AI-057
Target Audience: Club tennis players, pickleball converts, and weekend athletes aged 18–50
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI tennis-coach persona (`@PERSON_REFERENCE`) stands courtside on a quiet green-and-blue hardcourt (`@LOCATION_REFERENCE`, zero stray balls rolling), holding a sleek matte-black tennis racket by its throat (`@PRODUCT_REFERENCE`) at chest-right while explaining why the 'waiter's tray' forehand grip ruins serve power.

## Creative Objective

Establish sharp athletic coaching authority for `@PERSON_REFERENCE` with clean racket-string geometry.

## Why This Concept Works

Every beginner tennis player struggles with the Continental 'hammer' grip on serves. Holding the racket steady by the throat keeps the strings crisp without violent swinging blur.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the matte-black racket throat of `@PRODUCT_REFERENCE` lightly once while saying: "If your tennis serve always floats softly into the middle of the net, stop holding your racket like a frying pan."

## Required References

- `@PERSON_REFERENCE`: Athletic, energetic 31-year-old tennis coach with neat tied-back hair and confident gaze.
- `@VOICE_REFERENCE`: Crisp, motivating athletic-coach voice sample.
- `@PRODUCT_REFERENCE`: Matte-black graphite tennis racket held steadily by its throat with clean string bed
- `@OUTFIT_REFERENCE`: Crisp white technical polo shirt with navy collar trim and clean athletic shorts.
- `@LOCATION_REFERENCE`: Quiet sunlit outdoor blue-and-green hardcourt with soft-focus windscreen netting behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Athletic, energetic 31-year-old tennis coach with neat tied-back hair and confident gaze)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit outdoor blue-and-green hardcourt with soft-focus windscreen netting behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black graphite tennis racket held steadily by its throat with clean string bed); `@OUTFIT_REFERENCE` (Crisp white technical polo shirt with navy collar trim and clean athletic shorts)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot courtside. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` by the throat at chest-right, tapping it lightly once while delivering the frying-pan-grip hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the racket steady and delivers the Continental-hammer-grip payoff.

## Main Production Prompt

### A. Video Objective
Establish sharp athletic coaching authority for `@PERSON_REFERENCE` with clean racket-string geometry.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Athletic, energetic 31-year-old tennis coach with neat tied-back hair and confident gaze) wearing `@OUTFIT_REFERENCE` (Crisp white technical polo shirt with navy collar trim and clean athletic shorts). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit outdoor blue-and-green hardcourt with soft-focus windscreen netting behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent lens on a locked tripod, f/2.4 courtside bokeh.

### F. Lighting
Bright morning daylight from camera-left with clean court bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot courtside. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` by the throat at chest-right, tapping it lightly once while delivering the frying-pan-grip hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the racket steady and delivers the Continental-hammer-grip payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your tennis serve always floats softly into the middle of the net, stop holding your racket like a frying pan. Switch to the Continental hammer grip—instant snap and spin." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, racket strings shimmering or warping, swinging racket mid-dialogue, stray balls spawning, or lip-sync drift.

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
