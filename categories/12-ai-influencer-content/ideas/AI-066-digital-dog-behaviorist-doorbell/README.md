# AI-066: The Digital Dog-Behaviorist Doorbell-Bark Calm Reset

Category: AI Influencer Content
Subcategory: Pet & Lifestyle Personas
Concept ID: AI-066
Target Audience: Dog owners dealing with reactive barking at guests or deliveries aged 24–58
Recommended Platform: TikTok / Instagram Reels / Facebook Reels (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI canine-behaviorist persona (`@PERSON_REFERENCE`) sits calmly in a bright, quiet apartment living room (`@LOCATION_REFERENCE`, zero barking dogs in frame so audio/visual stay crisp), explaining why yelling 'QUIET!' at a barking dog sounds like you're barking along with them—and how the 'place mat' cue fixes it.

## Creative Objective

Grow `@PERSON_REFERENCE` as a calm, science-backed pet-behavior expert.

## Why This Concept Works

'Why yelling quiet makes your dog bark louder' is a huge viral aha-moment for dog owners. Keeping the living room calm and pet-free during the talking-head explanation ensures crisp lip-sync.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` raises one open palm in a calm 'stop' gesture once while saying: "Every time you yell 'QUIET!' when your dog barks at the doorbell, your dog thinks you're barking right along with them."

## Required References

- `@PERSON_REFERENCE`: Calm, reassuring 35-year-old canine behaviorist with warm smile and composed demeanor.
- `@VOICE_REFERENCE`: Calm, reassuring behaviorist voice sample.
- `@OUTFIT_REFERENCE`: Soft heather-sage knit crewneck sweater and dark casual trousers.
- `@LOCATION_REFERENCE`: Bright, tidy apartment living room with soft-focus linen sofa and neutral plaster wall behind (zero pets in frame).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Calm, reassuring 35-year-old canine behaviorist with warm smile and composed demeanor)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, tidy apartment living room with soft-focus linen sofa and neutral plaster wall behind (zero pets in frame))
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft heather-sage knit crewneck sweater and dark casual trousers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot seated in the living room. `@PERSON_REFERENCE` raises one open calm hand once and delivers the yelling-quiet hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers their hand calmly and delivers the 'go to your mat' reward payoff.

## Main Production Prompt

### A. Video Objective
Grow `@PERSON_REFERENCE` as a calm, science-backed pet-behavior expert.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Calm, reassuring 35-year-old canine behaviorist with warm smile and composed demeanor) wearing `@OUTFIT_REFERENCE` (Soft heather-sage knit crewneck sweater and dark casual trousers). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, tidy apartment living room with soft-focus linen sofa and neutral plaster wall behind (zero pets in frame). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 living room bokeh.

### F. Lighting
Soft morning window daylight from camera-left with warm interior bounce fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot seated in the living room. `@PERSON_REFERENCE` raises one open calm hand once and delivers the yelling-quiet hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` lowers their hand calmly and delivers the 'go to your mat' reward payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Every time you yell 'QUIET!' when your dog barks at the doorbell, your dog thinks you're barking right along with them. Stay silent, point to their mat, and reward calm." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, stray dogs spawning in background, sudden barking sound effects, distorted fingers, or lip-sync drift.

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
