# AI-056: The Virtual Urban Sketcher Pocket Watercolor Kit Hook

Category: AI Influencer Content
Subcategory: Creative & Art Personas
Concept ID: AI-056
Target Audience: Travel sketchers, watercolor beginners, and creative hobbyists aged 18–50
Recommended Platform: Instagram Reels / TikTok / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI urban-sketcher persona (`@PERSON_REFERENCE`) sits at a quiet sunlit park stone bench holding a closed walnut pocket watercolor palette box (`@PRODUCT_REFERENCE`) at chest-right, sharing why sketching a 10-minute café awning beats taking 500 forgettable phone photos on vacation.

## Creative Objective

Build an inspiring, tactile travel-art persona (`@PERSON_REFERENCE`) with warm outdoor daylight and clean closed-palette geometry.

## Why This Concept Works

Travel sketching and analog creativity are booming on Reels and Pinterest. Keeping the wooden palette closed avoids tiny wet paint pans bleeding or smearing.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the smooth walnut lid of `@PRODUCT_REFERENCE` lightly once while saying: "If you take five hundred vacation photos every trip and never look at them again, pack a pocket sketchbook instead."

## Required References

- `@PERSON_REFERENCE`: Expressive, warm 28-year-old travel illustrator with soft wavy hair and curious artistic eyes.
- `@VOICE_REFERENCE`: Warm, inspiring creative-storyteller voice sample.
- `@PRODUCT_REFERENCE`: Compact closed walnut-wood pocket watercolor palette box with brass clasp
- `@OUTFIT_REFERENCE`: Soft terracotta linen overshirt over a cream cotton tee and khaki chinos.
- `@LOCATION_REFERENCE`: Quiet sunlit European-style stone park bench with soft-focus olive trees behind and still air.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Expressive, warm 28-year-old travel illustrator with soft wavy hair and curious artistic eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit European-style stone park bench with soft-focus olive trees behind and still air)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact closed walnut-wood pocket watercolor palette box with brass clasp); `@OUTFIT_REFERENCE` (Soft terracotta linen overshirt over a cream cotton tee and khaki chinos)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot seated on the stone bench. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, tapping the walnut lid once and delivering the 500-photos hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the 10-minute-memory payoff.

## Main Production Prompt

### A. Video Objective
Build an inspiring, tactile travel-art persona (`@PERSON_REFERENCE`) with warm outdoor daylight and clean closed-palette geometry.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Expressive, warm 28-year-old travel illustrator with soft wavy hair and curious artistic eyes) wearing `@OUTFIT_REFERENCE` (Soft terracotta linen overshirt over a cream cotton tee and khaki chinos). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit European-style stone park bench with soft-focus olive trees behind and still air. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 soft park bokeh.

### F. Lighting
Warm late-morning sunlight from camera-left with soft stone bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot seated on the stone bench. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` at chest-right, tapping the walnut lid once and delivering the 500-photos hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the 10-minute-memory payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If you take five hundred vacation photos every trip and never look at them again, pack a pocket sketchbook instead. Ten minutes of painting locks a place in your memory forever." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, palette box snapping open mid-sentence, wet paint spilling, pedestrians spawning behind, or lip-sync drift.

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
