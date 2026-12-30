# AI-065: The Virtual Ceramicist Studio Wheel-Throwing Lesson

Category: AI Influencer Content
Subcategory: Creative & Craft Personas
Concept ID: AI-065
Target Audience: Pottery beginners, makers, and slow-living art fans aged 20–50
Recommended Platform: Instagram Reels / TikTok / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI pottery-studio persona (`@PERSON_REFERENCE`) stands in a sunlit ceramic studio wearing a clean canvas potter's apron (`@OUTFIT_REFERENCE`), holding a finished speckled stoneware mug (`@PRODUCT_REFERENCE`, completely dry and fired) at chest-right while sharing the #1 beginner wheel-throwing lesson ('slow the wheel down when centering—speed creates wobble').

## Creative Objective

Establish an inspiring, tactile artisan-craft persona (`@PERSON_REFERENCE`) with warm studio textures.

## Why This Concept Works

Pottery reels soothe viewers and attract huge craft communities. Holding a finished dry stoneware mug instead of spinning wet slippery clay avoids mud-splash distortion.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the smooth speckled ceramic handle of `@PRODUCT_REFERENCE` lightly once while saying: "If your clay keeps flying off the pottery wheel every time you try to center it, slow your foot pedal down."

## Required References

- `@PERSON_REFERENCE`: Calm, artistic 31-year-old ceramicist with neat tied-back hair and warm thoughtful smile.
- `@VOICE_REFERENCE`: Calm, inspiring artisan-teacher voice sample.
- `@PRODUCT_REFERENCE`: Handcrafted speckled-ivory stoneware ceramic mug held steadily by its base at chest-right
- `@OUTFIT_REFERENCE`: Natural tan-canvas potter's apron over a soft cream linen short-sleeve shirt.
- `@LOCATION_REFERENCE`: Sunlit pottery studio with soft-focus wooden drying shelves holding quiet bisque pots in the background.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Calm, artistic 31-year-old ceramicist with neat tied-back hair and warm thoughtful smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pottery studio with soft-focus wooden drying shelves holding quiet bisque pots in the background)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Handcrafted speckled-ivory stoneware ceramic mug held steadily by its base at chest-right); `@OUTFIT_REFERENCE` (Natural tan-canvas potter's apron over a soft cream linen short-sleeve shirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the sunlit studio. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the handle lightly once while delivering the flying-clay hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the stoneware mug steady and delivers the steady-hands-slow-wheel payoff.

## Main Production Prompt

### A. Video Objective
Establish an inspiring, tactile artisan-craft persona (`@PERSON_REFERENCE`) with warm studio textures.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Calm, artistic 31-year-old ceramicist with neat tied-back hair and warm thoughtful smile) wearing `@OUTFIT_REFERENCE` (Natural tan-canvas potter's apron over a soft cream linen short-sleeve shirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pottery studio with soft-focus wooden drying shelves holding quiet bisque pots in the background. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 studio bokeh.

### F. Lighting
Warm morning sunlight from a tall studio window at camera-left with soft wood bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the sunlit studio. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the handle lightly once while delivering the flying-clay hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the stoneware mug steady and delivers the steady-hands-slow-wheel payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your clay keeps flying off the pottery wheel every time you try to center it, slow your foot pedal down. Lock your elbows to your ribs, breathe slow, and let the clay find center." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, wet mud or spinning clay wheel in foreground, mug handle morphing, distorted fingers, or lip-sync drift.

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
