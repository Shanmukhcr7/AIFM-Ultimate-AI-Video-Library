# AI-089: The Digital Declutter Mentor 90-Day-Box Rule

Category: AI Influencer Content
Subcategory: Home Organization Personas
Concept ID: AI-089
Target Audience: Minimalist beginners and apartment downsizers aged 22–52
Recommended Platform: TikTok / Instagram Reels / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI decluttering mentor (`@PERSON_REFERENCE`) stands in a bright, serene living room beside a neat, closed matte-kraft storage box (`@PRODUCT_REFERENCE`, resting stationary on a table/ottoman at lower-right), sharing the painless '90-day maybe-box' trick for letting go of clutter without regret.

## Creative Objective

Grow `@PERSON_REFERENCE` as a gentle, practical decluttering guide.

## Why This Concept Works

People freeze when deciding whether to donate 'just-in-case' items. A neat closed box on the table anchors the exact '90-day test' visually.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the closed kraft lid of `@PRODUCT_REFERENCE` lightly once while saying: "If you can't decide whether to donate old clothes or keep them 'just in case,' seal them in one box today."

## Required References

- `@PERSON_REFERENCE`: Warm, calm 33-year-old decluttering mentor with gentle smile and relaxed posture.
- `@VOICE_REFERENCE`: Calm, encouraging lifestyle-mentor voice sample.
- `@PRODUCT_REFERENCE`: Neat closed matte-kraft cardboard storage box resting stationary at lower-right
- `@OUTFIT_REFERENCE`: Softoat-cream ribbed knit sweater and clean dark trousers.
- `@LOCATION_REFERENCE`: Bright, airy minimalist living room with clean plaster wall and soft morning light.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, calm 33-year-old decluttering mentor with gentle smile and relaxed posture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, airy minimalist living room with clean plaster wall and soft morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Neat closed matte-kraft cardboard storage box resting stationary at lower-right); `@OUTFIT_REFERENCE` (Softoat-cream ribbed knit sweater and clean dark trousers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot beside the closed box. `@PERSON_REFERENCE` taps the kraft lid lightly once and delivers the 'just-in-case' hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly on the box and delivers the 'don't open in 90 days = donate' payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a gentle, practical decluttering guide.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, calm 33-year-old decluttering mentor with gentle smile and relaxed posture) wearing `@OUTFIT_REFERENCE` (Softoat-cream ribbed knit sweater and clean dark trousers). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, airy minimalist living room with clean plaster wall and soft morning light. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod, f/2.5 clean living-room depth.

### F. Lighting
Bright morning window daylight from camera-left with soft room bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot beside the closed box. `@PERSON_REFERENCE` taps the kraft lid lightly once and delivers the 'just-in-case' hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly on the box and delivers the 'don't open in 90 days = donate' payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If you can't decide whether to donate old clothes or keep them 'just in case,' seal them in one box today. If you don't open it in ninety days, donate it unopened." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, box opening or clothes spilling out, messy room clutter, distorted fingers, or lip-sync drift.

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
