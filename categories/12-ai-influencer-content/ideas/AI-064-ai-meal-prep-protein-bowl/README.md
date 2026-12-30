# AI-064: The AI Meal-Prep Nutritionist 3-Ingredient Protein Bowl

Category: AI Influencer Content
Subcategory: Health & Nutrition Personas
Concept ID: AI-064
Target Audience: Busy gym-goers and college meal-preppers aged 19–40
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI fitness-nutritionist persona (`@PERSON_REFERENCE`) stands behind a bright kitchen counter beside a stationary ceramic bowl neatly filled with grilled chicken, rice, and avocado (`@PRODUCT_REFERENCE`), sharing why 12-ingredient macro recipes fail on Tuesday nights when a 3-ingredient repeatable formula actually sticks.

## Creative Objective

Grow `@PERSON_REFERENCE` as a realistic, anti-overcomplication nutrition mentor.

## Why This Concept Works

Busy people abandon complicated meal-prep recipes by week two. Keeping the finished ceramic bowl stationary on the counter avoids eating/forking artifacts while looking delicious.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the counter lightly beside `@PRODUCT_REFERENCE` while saying: "If your Sunday meal prep always dies by Wednesday because recipes take two hours, shrink your dinner down to three ingredients."

## Required References

- `@PERSON_REFERENCE`: Fit, approachable 28-year-old nutrition coach with warm smile and healthy glow.
- `@VOICE_REFERENCE`: Upbeat, practical fitness-nutrition voice sample.
- `@PRODUCT_REFERENCE`: Wide matte-white ceramic bowl neatly filled with sliced grilled chicken, jasmine rice, and avocado resting stationary on the counter
- `@OUTFIT_REFERENCE`: Soft slate-blue athletic henley with sleeves pushed up to mid-forearm.
- `@LOCATION_REFERENCE`: Bright modern kitchen with white quartz counter and soft-focus pale subway tile behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Fit, approachable 28-year-old nutrition coach with warm smile and healthy glow)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright modern kitchen with white quartz counter and soft-focus pale subway tile behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Wide matte-white ceramic bowl neatly filled with sliced grilled chicken, jasmine rice, and avocado resting stationary on the counter); `@OUTFIT_REFERENCE` (Soft slate-blue athletic henley with sleeves pushed up to mid-forearm)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot behind the counter. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the quartz counter lightly and delivers the 2-hour-prep hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly toward the bowl and delivers the 10-minute repeatable protein payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a realistic, anti-overcomplication nutrition mentor.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Fit, approachable 28-year-old nutrition coach with warm smile and healthy glow) wearing `@OUTFIT_REFERENCE` (Soft slate-blue athletic henley with sleeves pushed up to mid-forearm). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright modern kitchen with white quartz counter and soft-focus pale subway tile behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod angled slightly across the counter.

### F. Lighting
Bright morning window daylight from camera-left highlighting the fresh food and clean quartz.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot behind the counter. `@PRODUCT_REFERENCE` rests stationary at lower-right; `@PERSON_REFERENCE` taps the quartz counter lightly and delivers the 2-hour-prep hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly toward the bowl and delivers the 10-minute repeatable protein payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your Sunday meal prep always dies by Wednesday because recipes take two hours, shrink your dinner down to three ingredients. One protein, one carb, one healthy fat—ready in ten minutes." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, lifting fork to eat mid-sentence, food sliding or morphing inside the bowl, steam clouds, or lip-sync drift.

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
