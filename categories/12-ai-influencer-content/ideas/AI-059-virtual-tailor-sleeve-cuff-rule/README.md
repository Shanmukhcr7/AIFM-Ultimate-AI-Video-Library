# AI-059: The Virtual Menswear Tailor Sleeve-Length Cuff Rule

Category: AI Influencer Content
Subcategory: Fashion & Tailoring Personas
Concept ID: AI-059
Target Audience: Grooms, young professionals, and menswear shoppers aged 22–50
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI bespoke-tailor persona (`@PERSON_REFERENCE`) stands in a warm wood-and-wool tailoring studio (`@LOCATION_REFERENCE`), wearing a sharp navy suit jacket over a crisp white dress shirt showing exactly half an inch of white cuff (`@OUTFIT_REFERENCE`), explaining the #1 off-the-rack suit mistake.

## Creative Objective

Establish refined sartorial authority for `@PERSON_REFERENCE` with razor-sharp cuff and lapel tailoring.

## Why This Concept Works

Men save '3 suit fit rules' reels before weddings and interviews. Showing the exact half-inch white shirt cuff cleanly at chest-height teaches the rule visually on frame 1.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` touches the crisp half-inch white shirt cuff peeking from their navy jacket sleeve lightly once while saying: "You can spend two thousand dollars on a suit and still look sloppy if your jacket sleeves cover your shirt cuffs."

## Required References

- `@PERSON_REFERENCE`: Distinguished, sharp 36-year-old bespoke menswear tailor with neat beard and composed presence.
- `@VOICE_REFERENCE`: Refined, authoritative menswear-tailor voice sample.
- `@OUTFIT_REFERENCE`: Tailored midnight-navy wool suit jacket over a crisp white cotton dress shirt showing half an inch of cuff.
- `@LOCATION_REFERENCE`: Warm bespoke tailoring atelier with soft-focus walnut fabric shelves and warm brass lamp behind (no mirror behind head).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Distinguished, sharp 36-year-old bespoke menswear tailor with neat beard and composed presence)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm bespoke tailoring atelier with soft-focus walnut fabric shelves and warm brass lamp behind (no mirror behind head))
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Tailored midnight-navy wool suit jacket over a crisp white cotton dress shirt showing half an inch of cuff)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the atelier. `@PERSON_REFERENCE` brings their left forearm cleanly across chest-right, touching the crisp half-inch white cuff once while delivering the sloppy-suit hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers their arm smoothly and delivers the quarter-to-half-inch tailoring payoff.

## Main Production Prompt

### A. Video Objective
Establish refined sartorial authority for `@PERSON_REFERENCE` with razor-sharp cuff and lapel tailoring.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Distinguished, sharp 36-year-old bespoke menswear tailor with neat beard and composed presence) wearing `@OUTFIT_REFERENCE` (Tailored midnight-navy wool suit jacket over a crisp white cotton dress shirt showing half an inch of cuff). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm bespoke tailoring atelier with soft-focus walnut fabric shelves and warm brass lamp behind (no mirror behind head). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 atelier bokeh.

### F. Lighting
Soft studio daylight from camera-left balanced by warm brass ambient fill from behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the atelier. `@PERSON_REFERENCE` brings their left forearm cleanly across chest-right, touching the crisp half-inch white cuff once while delivering the sloppy-suit hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers their arm smoothly and delivers the quarter-to-half-inch tailoring payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "You can spend two thousand dollars on a suit and still look sloppy if your jacket sleeves cover your shirt cuffs. Show half an inch of white cuff—instant bespoke fit." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, shirt cuff disappearing or elongating, jacket buttons multiplying, mirror reflections behind head, or lip-sync drift.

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
