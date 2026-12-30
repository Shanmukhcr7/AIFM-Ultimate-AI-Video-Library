# AI-087: The AI Travel Photographer Golden-Hour Backlight Rule

Category: AI Influencer Content
Subcategory: Creative & Photography Personas
Concept ID: AI-087
Target Audience: Travelers, couples, and smartphone photographers aged 18–45
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI travel-photography coach (`@PERSON_REFERENCE`) stands on a sunlit stone overlook (`@LOCATION_REFERENCE`, zero crowds) with warm golden-hour rim light glowing along their hair and shoulders, explaining why facing the sun makes people squint—and putting the sun behind your subject creates instant magazine glow.

## Creative Objective

Demonstrate golden-hour backlighting visually through `@PERSON_REFERENCE`'s own lighting setup.

## Why This Concept Works

'Stop making your friends squint into the sun' is a viral, immediately actionable travel-photo tip. The prompt's own rim-light setup proves the lesson visually.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` gestures lightly toward the warm golden light behind their shoulder while saying: "Never make your friends stare straight into the sun for vacation photos—they squint and get harsh nose shadows."

## Required References

- `@PERSON_REFERENCE`: Adventurous, warm 27-year-old travel photographer with sun-kissed natural skin and bright smile.
- `@VOICE_REFERENCE`: Upbeat, inspiring photography-coach voice sample.
- `@OUTFIT_REFERENCE`: Soft olive-linen short-sleeve travel shirt.
- `@LOCATION_REFERENCE`: Quiet sunlit stone scenic overlook at golden hour with soft-focus distant hills behind (still air, zero crowds).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Adventurous, warm 27-year-old travel photographer with sun-kissed natural skin and bright smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit stone scenic overlook at golden hour with soft-focus distant hills behind (still air, zero crowds))
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft olive-linen short-sleeve travel shirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot on the sunlit overlook. `@PERSON_REFERENCE` gestures lightly toward the golden rim light behind their shoulder and delivers the squinting-friend hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the 'sun behind shoulder + tap to expose' payoff.

## Main Production Prompt

### A. Video Objective
Demonstrate golden-hour backlighting visually through `@PERSON_REFERENCE`'s own lighting setup.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Adventurous, warm 27-year-old travel photographer with sun-kissed natural skin and bright smile) wearing `@OUTFIT_REFERENCE` (Soft olive-linen short-sleeve travel shirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit stone scenic overlook at golden hour with soft-focus distant hills behind (still air, zero crowds). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 golden bokeh.

### F. Lighting
Warm golden-hour sunlight from camera-right-back (rim light) balanced by soft bounce fill on the face from camera-left.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot on the sunlit overlook. `@PERSON_REFERENCE` gestures lightly toward the golden rim light behind their shoulder and delivers the squinting-friend hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smiles warmly and delivers the 'sun behind shoulder + tap to expose' payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Never make your friends stare straight into the sun for vacation photos—they squint and get harsh nose shadows. Put the sun behind their shoulder and tap the screen on their face." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, blinding sun lens flares washing out the face, tourists spawning behind, wind-whipped hair, or lip-sync drift.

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
