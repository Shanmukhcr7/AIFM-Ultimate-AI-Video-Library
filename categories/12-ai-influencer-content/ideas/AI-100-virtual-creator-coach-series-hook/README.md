# AI-100: The Virtual Creator-Coach Consistent-Series Format

Category: AI Influencer Content
Subcategory: Creator & Strategy Personas
Concept ID: AI-100
Target Audience: Aspiring AI influencers, solo creators, and personal brands aged 18–45
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI creator-strategist persona (`@PERSON_REFERENCE`) sits in a warm modern creator studio (`@LOCATION_REFERENCE`), sharing the secret behind fast channel growth ('stop posting random one-off topics—build one repeatable 30-day episode format').

## Creative Objective

Close Category 12 with an evergreen creator-growth strategy hook for building recurring AI influencer series.

## Why This Concept Works

Repeatable series formats ('Day 1 of X') are the single fastest way to turn casual viewers into loyal subscribers.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` leans slightly forward with energetic clarity: "If your videos get stuck at three hundred views every week, stop inventing a brand-new format from scratch every single day."

## Required References

- `@PERSON_REFERENCE`: Charismatic, sharp 30-year-old creator strategist with warm smile and confident presence.
- `@VOICE_REFERENCE`: Engaging, confident creator-coach voice sample.
- `@OUTFIT_REFERENCE`: Tailored camel-tan overshirt over a crisp white crew-neck tee.
- `@LOCATION_REFERENCE`: Warm modern creator studio with soft-focus oak shelves and steady warm-amber practical lamp behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Charismatic, sharp 30-year-old creator strategist with warm smile and confident presence)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm modern creator studio with soft-focus oak shelves and steady warm-amber practical lamp behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Tailored camel-tan overshirt over a crisp white crew-neck tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the studio. `@PERSON_REFERENCE` leans slightly forward and delivers the 300-views hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly once open-palm and delivers the 'one repeatable series' payoff.

## Main Production Prompt

### A. Video Objective
Close Category 12 with an evergreen creator-growth strategy hook for building recurring AI influencer series.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Charismatic, sharp 30-year-old creator strategist with warm smile and confident presence.

### D. Environment, Physical Geography & Prop Continuity
Warm modern creator studio with soft-focus oak shelves and steady warm-amber practical lamp behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 studio bokeh.

### F. Lighting
Balanced 5000K key light from camera-left with warm amber studio rim light behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the studio. `@PERSON_REFERENCE` leans slightly forward and delivers the 300-views hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly once open-palm and delivers the 'one repeatable series' payoff.

### H. Audio
"If your videos get stuck at three hundred views every week, stop inventing a brand-new format from scratch every single day. Pick one repeatable series—same set, same promise."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, cluttered studio props, flickering lamps, distorted fingers, or lip-sync drift.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/`, anchoring Scene 2 to `@PREVIOUS_SCENE_LAST_FRAME`.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in `prompts/scenes/` with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate `@LOCATION_REFERENCE` using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as `@PREVIOUS_SCENE_LAST_FRAME`, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
