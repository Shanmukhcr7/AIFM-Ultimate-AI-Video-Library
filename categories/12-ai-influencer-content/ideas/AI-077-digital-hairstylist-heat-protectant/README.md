# AI-077: The Digital Hairstylist Heat-Protectant Mist Rule

Category: AI Influencer Content
Subcategory: Beauty & Haircare Personas
Concept ID: AI-077
Target Audience: Hair-styling enthusiasts and blow-dry users aged 18–45
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI salon-stylist persona (`@PERSON_REFERENCE`) stands in a bright, mirror-free studio holding a sleek matte-champagne heat-protectant spray bottle (`@PRODUCT_REFERENCE`, capped and idle) at chest-right, explaining why clamping a 400-degree flat iron over damp hair literally boils the hair shaft.

## Creative Objective

Establish trustworthy salon-pro education for `@PERSON_REFERENCE` with healthy, glossy hair continuity.

## Why This Concept Works

Heat-damage prevention is one of the highest-saving haircare niches. Keeping the bottle idle and capped avoids mist spray particles blurring the creator's face and glossy hair.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the matte-champagne cap of `@PRODUCT_REFERENCE` lightly once while saying: "If you ever hear a sizzle when your flat iron touches your hair, stop immediately—you're boiling your strands."

## Required References

- `@PERSON_REFERENCE`: Stylish, knowledgeable 30-year-old salon hairstylist with glossy, healthy layered hair.
- `@VOICE_REFERENCE`: Confident, warm salon-expert voice sample.
- `@PRODUCT_REFERENCE`: Sleek matte-champagne cylindrical heat-protectant spray bottle with closed cap
- `@OUTFIT_REFERENCE`: Crisp tailored matte-black short-sleeve salon top.
- `@LOCATION_REFERENCE`: Bright, clean modern salon corner with warm white plaster wall behind (no mirror behind head).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Stylish, knowledgeable 30-year-old salon hairstylist with glossy, healthy layered hair)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, clean modern salon corner with warm white plaster wall behind (no mirror behind head))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-champagne cylindrical heat-protectant spray bottle with closed cap); `@OUTFIT_REFERENCE` (Crisp tailored matte-black short-sleeve salon top)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the sunlit salon corner. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, tapping the cap lightly once while delivering the sizzling-hair hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the bottle steady and delivers the 100%-dry-plus-protectant payoff.

## Main Production Prompt

### A. Video Objective
Establish trustworthy salon-pro education for `@PERSON_REFERENCE` with healthy, glossy hair continuity.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Stylish, knowledgeable 30-year-old salon hairstylist with glossy, healthy layered hair) wearing `@OUTFIT_REFERENCE` (Crisp tailored matte-black short-sleeve salon top). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, clean modern salon corner with warm white plaster wall behind (no mirror behind head). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 salon bokeh.

### F. Lighting
Bright diffused daylight from camera-left highlighting healthy hair shine and matte-champagne bottle.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the sunlit salon corner. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, tapping the cap lightly once while delivering the sizzling-hair hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the bottle steady and delivers the 100%-dry-plus-protectant payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If you ever hear a sizzle when your flat iron touches your hair, stop immediately—you're boiling your strands. Wait until hair is 100% dry, mist protectant, and drop the heat." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, spray mist clouds spawning, hair strands melting, mirror reflections behind head, or lip-sync drift.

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
