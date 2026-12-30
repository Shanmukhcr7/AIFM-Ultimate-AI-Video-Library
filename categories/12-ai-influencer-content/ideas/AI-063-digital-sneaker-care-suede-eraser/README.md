# AI-063: The Digital Sneaker-Care Host Suede Eraser Rescue

Category: AI Influencer Content
Subcategory: Streetwear & Style Personas
Concept ID: AI-063
Target Audience: Sneaker collectors and suede-shoe owners aged 16–40
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI sneaker-care host (`@PERSON_REFERENCE`) stands in a sleek studio holding a clean tan suede sneaker (`@PRODUCT_REFERENCE`, neatly tucked laces) at chest-right, warning viewers never to scrub scuffed suede with soap and water—and to use a dry rubber suede eraser bar instead.

## Creative Objective

Build practical, high-save sneaker-maintenance authority for `@PERSON_REFERENCE` with clean shoe geometry.

## Why This Concept Works

Ruining expensive suede sneakers with water is a painful, relatable mistake. Holding one clean sneaker steadily at chest-right keeps the suede nap crisp with zero wet-foam artifacts.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the soft tan suede heel of `@PRODUCT_REFERENCE` lightly once while saying: "Never, ever scrub scuffed suede sneakers with soap and water—you'll permanently ruin the velvet nap."

## Required References

- `@PERSON_REFERENCE`: Sharp, stylish 25-year-old sneaker-care creator with crisp fade and engaging eyes.
- `@VOICE_REFERENCE`: Direct, knowledgeable streetwear-creator voice sample.
- `@PRODUCT_REFERENCE`: Single tan suede retro runner sneaker with neatly tucked cream laces held in clean side profile
- `@OUTFIT_REFERENCE`: Clean heavyweight washed-black crewneck sweatshirt.
- `@LOCATION_REFERENCE`: Modern minimalist sneaker studio with soft-focus dark matte shelving and warm amber bias glow behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Sharp, stylish 25-year-old sneaker-care creator with crisp fade and engaging eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Modern minimalist sneaker studio with soft-focus dark matte shelving and warm amber bias glow behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Single tan suede retro runner sneaker with neatly tucked cream laces held in clean side profile); `@OUTFIT_REFERENCE` (Clean heavyweight washed-black crewneck sweatshirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the studio. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in side profile at chest-right, tapping the tan suede heel once while delivering the no-water warning.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the sneaker steady and delivers the dry-rubber-eraser payoff.

## Main Production Prompt

### A. Video Objective
Build practical, high-save sneaker-maintenance authority for `@PERSON_REFERENCE` with clean shoe geometry.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Sharp, stylish 25-year-old sneaker-care creator with crisp fade and engaging eyes) wearing `@OUTFIT_REFERENCE` (Clean heavyweight washed-black crewneck sweatshirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Modern minimalist sneaker studio with soft-focus dark matte shelving and warm amber bias glow behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod, f/2.2 studio bokeh.

### F. Lighting
Balanced 5000K neutral key light from camera-left with warm amber rim from behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the studio. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` in side profile at chest-right, tapping the tan suede heel once while delivering the no-water warning.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the sneaker steady and delivers the dry-rubber-eraser payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Never, ever scrub scuffed suede sneakers with soap and water—you'll permanently ruin the velvet nap. Use a dry suede eraser and a soft brass brush instead—good as new." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, dangling untied shoelaces, soap foam or water droplets spawning, sneaker sole warping, or lip-sync drift.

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
