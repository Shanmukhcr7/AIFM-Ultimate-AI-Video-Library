# AI-061: The AI Solo-Travel Safety Host Hotel-Door Lock Tip

Category: AI Influencer Content
Subcategory: Travel & Safety Personas
Concept ID: AI-061
Target Audience: Solo travelers, female travelers, and business flyers aged 20–50
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI solo-travel mentor (`@PERSON_REFERENCE`) stands in a bright, calm hotel suite entryway (`@LOCATION_REFERENCE`), holding a compact matte-silver portable travel door lock (`@PRODUCT_REFERENCE`) at chest-right while sharing a calm, practical solo-travel safety habit for sleeping soundly in any hotel or Airbnb.

## Creative Objective

Establish high-trust, empowering solo-travel authority for `@PERSON_REFERENCE` with practical travel-safety advice.

## Why This Concept Works

Solo-travel safety tips earn massive saves and shares. Holding the compact aluminum door lock steady at chest-right keeps the hardware sharp without awkward door-jamming camera angles.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the brushed-metal plate of `@PRODUCT_REFERENCE` lightly once while saying: "If you travel solo and stay in hotels or Airbnbs, never rely on just the standard door latch at night."

## Required References

- `@PERSON_REFERENCE`: Poised, street-smart 29-year-old solo traveler with neat ponytail and calm, confident gaze.
- `@VOICE_REFERENCE`: Calm, reassuring solo-travel mentor voice sample.
- `@PRODUCT_REFERENCE`: Compact brushed-steel portable hotel door lock held steadily by its lower edge
- `@OUTFIT_REFERENCE`: Soft navy travel cardigan over a crisp white crew-neck tee.
- `@LOCATION_REFERENCE`: Bright, clean modern hotel suite wall with warm wood paneling softly blurred behind (no mirror behind head).

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Poised, street-smart 29-year-old solo traveler with neat ponytail and calm, confident gaze)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright, clean modern hotel suite wall with warm wood paneling softly blurred behind (no mirror behind head))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact brushed-steel portable hotel door lock held steadily by its lower edge); `@OUTFIT_REFERENCE` (Soft navy travel cardigan over a crisp white crew-neck tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the bright suite. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping it lightly once while delivering the hotel-latch hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the compact lock steady and delivers the 5-second-install peace-of-mind payoff.

## Main Production Prompt

### A. Video Objective
Establish high-trust, empowering solo-travel authority for `@PERSON_REFERENCE` with practical travel-safety advice.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Poised, street-smart 29-year-old solo traveler with neat ponytail and calm, confident gaze) wearing `@OUTFIT_REFERENCE` (Soft navy travel cardigan over a crisp white crew-neck tee). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright, clean modern hotel suite wall with warm wood paneling softly blurred behind (no mirror behind head). Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod.

### F. Lighting
Soft diffused daylight from a hotel suite window at camera-left with warm interior fill.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the bright suite. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping it lightly once while delivering the hotel-latch hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the compact lock steady and delivers the 5-second-install peace-of-mind payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If you travel solo and stay in hotels or Airbnbs, never rely on just the standard door latch at night. Slip a pocket door lock into the strike plate—five seconds, zero tools, total peace of mind." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, metal lock bending or morphing, mirror reflections behind the head, distorted fingers, or lip-sync drift.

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
