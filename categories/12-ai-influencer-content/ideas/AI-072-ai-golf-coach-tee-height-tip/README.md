# AI-072: The AI Golf Coach Tee-Height Driver Slice Fix

Category: AI Influencer Content
Subcategory: Sports & Golf Personas
Concept ID: AI-072
Target Audience: Weekend golfers and driving-range beginners aged 22–60
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI golf-instructor persona (`@PERSON_REFERENCE`) stands beside a quiet sunlit driving-range tee box (`@LOCATION_REFERENCE`, zero flying balls), holding a matte-black driver head (`@PRODUCT_REFERENCE`) calmly at waist-right while sharing a 15-second tee-height fix for weekend slices.

## Creative Objective

Establish sharp, encouraging golf-coaching authority for `@PERSON_REFERENCE` with crisp clubhead geometry.

## Why This Concept Works

Every weekend golfer battles a driver slice. Keeping the driver stationary at waist/chest-right avoids high-speed club-swing motion blur while delivering an instant range tip.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the matte-black driver crown of `@PRODUCT_REFERENCE` lightly once while saying: "If your driver slice keeps flying two fairways to the right, check how low you're teeing the ball."

## Required References

- `@PERSON_REFERENCE`: Friendly, athletic 34-year-old golf pro with neat visor-free hair and confident coach smile.
- `@VOICE_REFERENCE`: Calm, encouraging golf-pro voice sample.
- `@PRODUCT_REFERENCE`: Matte-black titanium golf driver held upright by the upper shaft so the clubhead sits cleanly at chest-right
- `@OUTFIT_REFERENCE`: Crisp pale-sage performance golf polo shirt and tailored khaki chinos.
- `@LOCATION_REFERENCE`: Quiet sunlit green driving-range tee box with soft-focus manicured fairway trees behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Friendly, athletic 34-year-old golf pro with neat visor-free hair and confident coach smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit green driving-range tee box with soft-focus manicured fairway trees behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black titanium golf driver held upright by the upper shaft so the clubhead sits cleanly at chest-right); `@OUTFIT_REFERENCE` (Crisp pale-sage performance golf polo shirt and tailored khaki chinos)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot on the sunlit tee box. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steady at chest-right, tapping the clubhead lightly once while delivering the slice hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the driver steady and delivers the 'half-ball above the crown' tee-height payoff.

## Main Production Prompt

### A. Video Objective
Establish sharp, encouraging golf-coaching authority for `@PERSON_REFERENCE` with crisp clubhead geometry.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Friendly, athletic 34-year-old golf pro with neat visor-free hair and confident coach smile) wearing `@OUTFIT_REFERENCE` (Crisp pale-sage performance golf polo shirt and tailored khaki chinos). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit green driving-range tee box with soft-focus manicured fairway trees behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent lens on a locked tripod, f/2.4 fairway bokeh.

### F. Lighting
Bright morning daylight from camera-left with clean turf bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot on the sunlit tee box. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steady at chest-right, tapping the clubhead lightly once while delivering the slice hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the driver steady and delivers the 'half-ball above the crown' tee-height payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your driver slice keeps flying two fairways to the right, check how low you're teeing the ball. Tee half the ball above the driver crown—instant straighter launch." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, golf shaft bending, swinging club mid-dialogue, flying golf balls, or lip-sync drift.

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
