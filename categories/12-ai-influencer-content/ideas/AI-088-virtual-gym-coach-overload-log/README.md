# AI-088: The Virtual Home-Gym Coach Progressive-Overload Log

Category: AI Influencer Content
Subcategory: Fitness & Strength Personas
Concept ID: AI-088
Target Audience: Home-gym lifters and beginner strength trainees aged 18–42
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI strength-coach persona (`@PERSON_REFERENCE`) stands in a clean, mirror-free home-gym corner holding a closed matte-black pocket workout logbook (`@PRODUCT_REFERENCE`) at chest-right, explaining why 'winging your weights' every week keeps you stuck—and tracking just one extra rep beats fancy workouts.

## Creative Objective

Establish disciplined, no-nonsense strength-coaching authority for `@PERSON_REFERENCE`.

## Why This Concept Works

'Why you look the exact same after 6 months in the gym' hits beginner lifters hard. Holding a closed pocket logbook avoids heavy barbell-lifting distortion and keeps focus on the coaching insight.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the matte-black cover of `@PRODUCT_REFERENCE` lightly once while saying: "If you've lifted the exact same dumbbells for six months with zero muscle change, stop guessing your weights."

## Required References

- `@PERSON_REFERENCE`: Fit, disciplined 30-year-old strength coach with athletic build and direct, motivating gaze.
- `@VOICE_REFERENCE`: Direct, motivating strength-coach voice sample.
- `@PRODUCT_REFERENCE`: Closed pocket-sized matte-black hardcover training logbook
- `@OUTFIT_REFERENCE`: Fitted heather-charcoal athletic crewneck tee.
- `@LOCATION_REFERENCE`: Clean, mirror-free modern home-gym corner with matte plaster wall and stationary kettlebell blurred at far edge.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Fit, disciplined 30-year-old strength coach with athletic build and direct, motivating gaze)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Clean, mirror-free modern home-gym corner with matte plaster wall and stationary kettlebell blurred at far edge)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Closed pocket-sized matte-black hardcover training logbook); `@OUTFIT_REFERENCE` (Fitted heather-charcoal athletic crewneck tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the home gym. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, tapping the cover once while delivering the same-dumbbells hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the closed logbook steady and delivers the 'beat last week by one rep' payoff.

## Main Production Prompt

### A. Video Objective
Establish disciplined, no-nonsense strength-coaching authority for `@PERSON_REFERENCE`.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Fit, disciplined 30-year-old strength coach with athletic build and direct, motivating gaze) wearing `@OUTFIT_REFERENCE` (Fitted heather-charcoal athletic crewneck tee). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Clean, mirror-free modern home-gym corner with matte plaster wall and stationary kettlebell blurred at far edge. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 gym bokeh.

### F. Lighting
Bright morning daylight from camera-left with clean bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the home gym. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, tapping the cover once while delivering the same-dumbbells hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the closed logbook steady and delivers the 'beat last week by one rep' payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If you've lifted the exact same dumbbells for six months with zero muscle change, stop guessing your weights. Write down every set—just beat last week by one rep." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, logbook opening with garbled handwriting, gym mirrors behind head, distorted fingers, or lip-sync drift.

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
