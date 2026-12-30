# AI-085: The Virtual Calligraphy Artist Brush-Pen Pressure Tip

Category: AI Influencer Content
Subcategory: Creative & Art Personas
Concept ID: AI-085
Target Audience: Hand-lettering beginners, bullet-journalers, and artists aged 16–42
Recommended Platform: TikTok / Instagram Reels / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI hand-lettering persona (`@PERSON_REFERENCE`) sits at a bright white studio desk holding a sleek matte-black dual-tip brush pen (`@PRODUCT_REFERENCE`, capped) at chest-right, sharing the single golden rule of modern calligraphy ('heavy pressure on downstrokes, feather-light on upstrokes').

## Creative Objective

Grow `@PERSON_REFERENCE` as a clear, encouraging hand-lettering instructor.

## Why This Concept Works

Hand-lettering beginners struggle until they learn the upstroke/downstroke pressure rule. Keeping the brush pen capped at chest-right avoids garbled cursive script on paper.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the capped brush pen (`@PRODUCT_REFERENCE`) lightly once while saying: "If your brush-pen lettering looks shaky and uneven, you're pressing the exact same weight in every direction."

## Required References

- `@PERSON_REFERENCE`: Warm, creative 26-year-old calligraphy artist with neat hair and bright, encouraging eyes.
- `@VOICE_REFERENCE`: Encouraging, clear art-teacher voice sample.
- `@PRODUCT_REFERENCE`: Sleek matte-black calligraphy brush pen with silver clip (cap securely closed)
- `@OUTFIT_REFERENCE`: Soft lavender-grey or oat-cream knit cardigan over a white tee.
- `@LOCATION_REFERENCE`: Bright, airy sunlit art desk with clean cream plaster wall behind (no messy ink bottles).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, creative 26-year-old calligraphy artist with neat hair and bright, encouraging eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, airy sunlit art desk with clean cream plaster wall behind (no messy ink bottles))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sleek matte-black calligraphy brush pen with silver clip (cap securely closed)); `@OUTFIT_REFERENCE` (Soft lavender-grey or oat-cream knit cardigan over a white tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot at the art desk. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` upright at chest-right, tapping it lightly once while delivering the shaky-lettering hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` traces a gentle downward/upward motion in the air once with the capped pen and delivers the golden rule.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a clear, encouraging hand-lettering instructor.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, creative 26-year-old calligraphy artist with neat hair and bright, encouraging eyes) wearing `@OUTFIT_REFERENCE` (Soft lavender-grey or oat-cream knit cardigan over a white tee). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, airy sunlit art desk with clean cream plaster wall behind (no messy ink bottles). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 studio bokeh.

### F. Lighting
Bright morning window daylight from camera-left with clean desk bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot at the art desk. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` upright at chest-right, tapping it lightly once while delivering the shaky-lettering hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` traces a gentle downward/upward motion in the air once with the capped pen and delivers the golden rule.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your brush-pen lettering looks shaky and uneven, you're pressing the exact same weight in every direction. Thick on the downstrokes, whisper-light on the upstrokes—instant flow." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, uncapping pen mid-sentence, garbled cursive text spawning, distorted fingers, or lip-sync drift.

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
