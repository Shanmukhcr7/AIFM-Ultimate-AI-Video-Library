# AI-080: The Digital UX Designer Mobile-Thumb-Zone Rule

Category: AI Influencer Content
Subcategory: Tech & Design Personas
Concept ID: AI-080
Target Audience: UI/UX designers, indie app builders, and product managers aged 20–42
Recommended Platform: LinkedIn Video / YouTube Shorts / TikTok (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI product-designer persona (`@PERSON_REFERENCE`) stands in a bright studio holding a matte-black smartphone (`@PRODUCT_REFERENCE`, screen facing away or dark/locked so zero UI text garbles) naturally in one hand at chest-right, demonstrating why placing primary checkout buttons at the top-left corner kills mobile conversion.

## Creative Objective

Establish practical mobile-UX authority for `@PERSON_REFERENCE` with natural one-handed phone ergonomics.

## Why This Concept Works

App designers and founders love crisp mobile ergonomics rules. Holding the phone naturally in one hand while tapping the lower thumb-sweep arc makes the UX principle obvious immediately.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` naturally in one hand and sweeps their thumb gently across the lower third while saying: "If your app puts the main 'Buy' or 'Back' button at the top-left corner, you're forcing users to stretch."

## Required References

- `@PERSON_REFERENCE`: Sharp, approachable 29-year-old UX product designer with clean styling and thoughtful gaze.
- `@VOICE_REFERENCE`: Clear, insightful design-mentor voice sample.
- `@PRODUCT_REFERENCE`: Sleek matte-black smartphone held naturally in one hand (screen dark/turned slightly away)
- `@OUTFIT_REFERENCE`: Soft slate-grey mock-neck knit top.
- `@LOCATION_REFERENCE`: Bright minimalist product-design studio with clean warm-white wall behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Sharp, approachable 29-year-old UX product designer with clean styling and thoughtful gaze)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright minimalist product-design studio with clean warm-white wall behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-black smartphone held naturally in one hand (screen dark/turned slightly away)); `@OUTFIT_REFERENCE` (Soft slate-grey mock-neck knit top)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the studio. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in one hand at chest-right, sweeping their thumb naturally across the lower zone while delivering the top-left-button hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the phone steady and delivers the bottom-thumb-zone conversion payoff.

## Main Production Prompt

### A. Video Objective
Establish practical mobile-UX authority for `@PERSON_REFERENCE` with natural one-handed phone ergonomics.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Sharp, approachable 29-year-old UX product designer with clean styling and thoughtful gaze) wearing `@OUTFIT_REFERENCE` (Soft slate-grey mock-neck knit top). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright minimalist product-design studio with clean warm-white wall behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 studio bokeh.

### F. Lighting
Soft natural studio window daylight from camera-left with clean bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the studio. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in one hand at chest-right, sweeping their thumb naturally across the lower zone while delivering the top-left-button hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the phone steady and delivers the bottom-thumb-zone conversion payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your app puts the main 'Buy' or 'Back' button at the top-left corner, you're forcing users to stretch. Keep primary actions inside the natural bottom thumb arc." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, garbled app UI text glowing on screen, extra fingers wrapping the phone, or lip-sync drift.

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
