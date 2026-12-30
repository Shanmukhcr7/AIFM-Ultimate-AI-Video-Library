# AI-075: The AI Sommelier Chilled-Red-Wine Fridge Tip

Category: AI Influencer Content
Subcategory: Culinary & Beverage Personas
Concept ID: AI-075
Target Audience: Casual wine drinkers and dinner-party hosts aged 24–55
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI sommelier persona (`@PERSON_REFERENCE`) stands beside a warm dining room sideboard where an unopened dark-green bottle of Pinot Noir (`@PRODUCT_REFERENCE`, corked/sealed) rests stationary at lower-right, busting the myth that red wine should be served at warm 75-degree room temperature.

## Creative Objective

Grow `@PERSON_REFERENCE` as an approachable, zero-snobbery wine educator.

## Why This Concept Works

'Put your red wine in the fridge for 20 minutes before serving' is an instant dinner-party game-changer. Keeping the bottle sealed and stationary avoids pouring/glass-clink artifacts.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the dark glass shoulder of `@PRODUCT_REFERENCE` lightly once while saying: "Stop drinking your red wine at warm seventy-five-degree room temperature—it tastes flat and overly alcoholic."

## Required References

- `@PERSON_REFERENCE`: Charismatic, approachable 33-year-old sommelier with warm smile and effortless poise.
- `@VOICE_REFERENCE`: Warm, approachable sommelier voice sample.
- `@PRODUCT_REFERENCE`: Unopened matte dark-green glass Pinot Noir wine bottle with minimalist cream label resting stationary on oak sideboard
- `@OUTFIT_REFERENCE`: Soft espresso-brown tailored vest over a crisp white rolled-sleeve shirt.
- `@LOCATION_REFERENCE`: Warm candlelit-style dining room corner with soft-focus plaster wall and oak sideboard at lower-right.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Charismatic, approachable 33-year-old sommelier with warm smile and effortless poise)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm candlelit-style dining room corner with soft-focus plaster wall and oak sideboard at lower-right)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Unopened matte dark-green glass Pinot Noir wine bottle with minimalist cream label resting stationary on oak sideboard); `@OUTFIT_REFERENCE` (Soft espresso-brown tailored vest over a crisp white rolled-sleeve shirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot beside the sideboard. `@PRODUCT_REFERENCE` sits stationary at lower-right; `@PERSON_REFERENCE` taps the bottle shoulder once and delivers the warm-red-wine hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly beside the bottle and delivers the 20-minute-fridge-chill payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as an approachable, zero-snobbery wine educator.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Charismatic, approachable 33-year-old sommelier with warm smile and effortless poise) wearing `@OUTFIT_REFERENCE` (Soft espresso-brown tailored vest over a crisp white rolled-sleeve shirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm candlelit-style dining room corner with soft-focus plaster wall and oak sideboard at lower-right. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 warm dining bokeh.

### F. Lighting
Soft late-afternoon daylight from camera-left balanced by warm ambient interior bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot beside the sideboard. `@PRODUCT_REFERENCE` sits stationary at lower-right; `@PERSON_REFERENCE` taps the bottle shoulder once and delivers the warm-red-wine hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly beside the bottle and delivers the 20-minute-fridge-chill payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Stop drinking your red wine at warm seventy-five-degree room temperature—it tastes flat and overly alcoholic. Twenty minutes in the fridge brings out all the crisp fruit." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, pouring wine mid-sentence, bottle label text scrambling, corks popping, or lip-sync drift.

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
