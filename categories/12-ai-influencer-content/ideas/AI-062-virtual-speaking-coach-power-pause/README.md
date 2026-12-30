# AI-062: The Virtual Public-Speaking Coach Pause-Before-Answer

Category: AI Influencer Content
Subcategory: Communication & Leadership Personas
Concept ID: AI-062
Target Audience: Presenters, managers, and anxious speakers aged 22–50
Recommended Platform: LinkedIn Video / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI executive-speaking coach (`@PERSON_REFERENCE`) stands in a bright modern studio (`@LOCATION_REFERENCE`), wearing crisp smart-casual attire (`@OUTFIT_REFERENCE`), demonstrating how replacing 'um' and 'uh' with a calm 1-second breath immediately makes any speaker sound twice as confident.

## Creative Objective

Establish charismatic communication-coaching authority for `@PERSON_REFERENCE` with crystal-clear vocal pacing.

## Why This Concept Works

'How to stop saying um in meetings' is an evergreen LinkedIn/TikTok viral topic. Direct 50mm eye contact and a clean deliberate pause demonstrate the lesson in real time.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` places one open palm lightly against their chest once while saying: "If you say 'um' and 'like' every three seconds during work presentations, don't try to talk faster—do this."

## Required References

- `@PERSON_REFERENCE`: Charismatic, poised 33-year-old public-speaking coach with warm expression and strong posture.
- `@VOICE_REFERENCE`: Resonant, articulate speaking-coach voice sample.
- `@OUTFIT_REFERENCE`: Tailored olive-slate blazer over a soft ivory crew-neck knit top.
- `@LOCATION_REFERENCE`: Bright minimalist communication studio with warm acoustic plaster wall and soft-focus plant leaf at frame-left.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Charismatic, poised 33-year-old public-speaking coach with warm expression and strong posture)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright minimalist communication studio with warm acoustic plaster wall and soft-focus plant leaf at frame-left)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Tailored olive-slate blazer over a soft ivory crew-neck knit top)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the studio. `@PERSON_REFERENCE` places one open palm lightly at chest-center once and delivers the filler-words hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers their hand, demonstrates a calm 1-second silent breath, and delivers the authority payoff.

## Main Production Prompt

### A. Video Objective
Establish charismatic communication-coaching authority for `@PERSON_REFERENCE` with crystal-clear vocal pacing.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Charismatic, poised 33-year-old public-speaking coach with warm expression and strong posture) wearing `@OUTFIT_REFERENCE` (Tailored olive-slate blazer over a soft ivory crew-neck knit top). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright minimalist communication studio with warm acoustic plaster wall and soft-focus plant leaf at frame-left. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 shallow depth of field.

### F. Lighting
Soft diffused studio daylight from camera-left with clean bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the studio. `@PERSON_REFERENCE` places one open palm lightly at chest-center once and delivers the filler-words hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers their hand, demonstrates a calm 1-second silent breath, and delivers the authority payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If you say 'um' and 'like' every three seconds during work presentations, don't try to talk faster—do this. Close your mouth, take one silent breath, and start clean. Silence sounds like confidence." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, exaggerated hand waving, blazer lapels shifting, distorted fingers, or lip-sync drift.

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
