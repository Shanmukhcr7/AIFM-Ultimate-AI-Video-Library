# AI-070: The AI Home-Organizing Coach Entryway Drop-Zone Basket

Category: AI Influencer Content
Subcategory: Home Organization Personas
Concept ID: AI-070
Target Audience: Busy families, apartment dwellers, and clutter-stressed homeowners aged 24–55
Recommended Platform: TikTok / Instagram Reels / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI home-organizing coach (`@PERSON_REFERENCE`) stands in a bright, calm entryway beside a clean oak console table holding one neat woven seagrass catch-all basket (`@PRODUCT_REFERENCE`, stationary at lower-right), sharing the 'one-basket drop-zone rule' that ends frantic 8 AM key-and-sunglasses hunts.

## Creative Objective

Grow `@PERSON_REFERENCE` as a warm, practical home-organization mentor with serene entryway styling.

## Why This Concept Works

'Always losing your keys five minutes before leaving' is universal. Placing one structured woven basket stationary on the entryway table creates instant calm and clean geometry.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the braided rim of `@PRODUCT_REFERENCE` lightly once while saying: "If you spend ten minutes every morning tearing your house apart looking for keys and sunglasses, create one drop-zone."

## Required References

- `@PERSON_REFERENCE`: Warm, organized 34-year-old home-organization coach with bright smile and tidy hair.
- `@VOICE_REFERENCE`: Warm, encouraging home-coach voice sample.
- `@PRODUCT_REFERENCE`: Structured woven natural seagrass catch-all basket resting stationary on an oak entryway console
- `@OUTFIT_REFERENCE`: Soft chambray-blue linen shirt with neatly rolled sleeves.
- `@LOCATION_REFERENCE`: Bright, clutter-free apartment entryway with pale plaster wall behind and oak console table at lower-right.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, organized 34-year-old home-organization coach with bright smile and tidy hair)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, clutter-free apartment entryway with pale plaster wall behind and oak console table at lower-right)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Structured woven natural seagrass catch-all basket resting stationary on an oak entryway console); `@OUTFIT_REFERENCE` (Soft chambray-blue linen shirt with neatly rolled sleeves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the sunlit entryway. `@PRODUCT_REFERENCE` sits stationary at lower-right; `@PERSON_REFERENCE` taps the braided rim once and delivers the morning-key-hunt hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly beside the basket and delivers the 2-second habit payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a warm, practical home-organization mentor with serene entryway styling.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, organized 34-year-old home-organization coach with bright smile and tidy hair) wearing `@OUTFIT_REFERENCE` (Soft chambray-blue linen shirt with neatly rolled sleeves). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, clutter-free apartment entryway with pale plaster wall behind and oak console table at lower-right. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod, f/2.5 crisp entryway depth.

### F. Lighting
Bright morning daylight from an entryway window at camera-left with clean wall bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the sunlit entryway. `@PRODUCT_REFERENCE` sits stationary at lower-right; `@PERSON_REFERENCE` taps the braided rim once and delivers the morning-key-hunt hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` rests one hand calmly beside the basket and delivers the 2-second habit payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If you spend ten minutes every morning tearing your house apart looking for keys and sunglasses, create one drop-zone. One basket by the door—everything lands there, zero morning panic." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, basket warping or unraveling, loose keys spilling out, cluttered coats behind head, or lip-sync drift.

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
