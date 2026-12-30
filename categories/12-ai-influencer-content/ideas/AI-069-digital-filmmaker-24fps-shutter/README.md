# AI-069: The Digital Filmmaker Smartphone 24fps Shutter Rule

Category: AI Influencer Content
Subcategory: Creator & Filmmaking Personas
Concept ID: AI-069
Target Audience: Mobile filmmakers, YouTube creators, and aspiring directors aged 18–40
Recommended Platform: YouTube Shorts / TikTok / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI filmmaking-mentor persona (`@PERSON_REFERENCE`) sits in a moody, clean editing studio (`@LOCATION_REFERENCE`), holding a matte-black smartphone in a sleek aluminum rig cage (`@PRODUCT_REFERENCE`, screen facing away so zero UI text garbles) at chest-right while revealing the #1 setting that makes phone video look like cinema ('lock 24fps and 1/48 shutter speed').

## Creative Objective

Establish sharp, practical cinematography authority for `@PERSON_REFERENCE` with clean camera-rig geometry.

## Why This Concept Works

'How to make your iPhone look like an ARRI cinema camera' is a perennial creator-favorite topic. Holding the rigged smartphone screen-away keeps the hardware sharp without garbled camera-app UI.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the matte-black aluminum rig edge of `@PRODUCT_REFERENCE` lightly once while saying: "If your smartphone videos look jittery and cheap like security-cam footage, change one camera setting right now."

## Required References

- `@PERSON_REFERENCE`: Sharp, creative 27-year-old indie filmmaker with neat stubble and expressive director eyes.
- `@VOICE_REFERENCE`: Crisp, enthusiastic filmmaker-educator voice sample.
- `@PRODUCT_REFERENCE`: Matte-black smartphone mounted inside a compact anodized aluminum filmmaker cage (screen turned away from lens)
- `@OUTFIT_REFERENCE`: Clean matte-black heavyweight crewneck sweatshirt.
- `@LOCATION_REFERENCE`: Moody modern color-grading studio with soft-focus dark acoustic walls and steady warm-amber desk bias glow.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Sharp, creative 27-year-old indie filmmaker with neat stubble and expressive director eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody modern color-grading studio with soft-focus dark acoustic walls and steady warm-amber desk bias glow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-black smartphone mounted inside a compact anodized aluminum filmmaker cage (screen turned away from lens)); `@OUTFIT_REFERENCE` (Clean matte-black heavyweight crewneck sweatshirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the studio. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the cage frame once while delivering the security-cam hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the rig steady and delivers the 24fps 180-degree shutter payoff.

## Main Production Prompt

### A. Video Objective
Establish sharp, practical cinematography authority for `@PERSON_REFERENCE` with clean camera-rig geometry.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Sharp, creative 27-year-old indie filmmaker with neat stubble and expressive director eyes) wearing `@OUTFIT_REFERENCE` (Clean matte-black heavyweight crewneck sweatshirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Moody modern color-grading studio with soft-focus dark acoustic walls and steady warm-amber desk bias glow. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent lens on a locked tripod, f/2.2 shallow depth of field.

### F. Lighting
Balanced 5000K soft key light from camera-left with warm amber rim from behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the studio. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the cage frame once while delivering the security-cam hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the rig steady and delivers the 24fps 180-degree shutter payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your smartphone videos look jittery and cheap like security-cam footage, change one camera setting right now. Shoot 24 frames per second at a 1/48th shutter—instant cinema motion blur." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, phone screen facing camera with garbled UI, flashing RGB lights, dangling mic cables, or lip-sync drift.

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
