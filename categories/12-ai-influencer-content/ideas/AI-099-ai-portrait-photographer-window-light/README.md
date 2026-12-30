# AI-099: The AI Portrait Photographer 45-Degree Window Light

Category: AI Influencer Content
Subcategory: Creative & Photography Personas
Concept ID: AI-099
Target Audience: Portrait shooters and creators filming at home aged 18–45
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI portrait photographer (`@PERSON_REFERENCE`) stands at a 45-degree angle beside a large bright studio window (`@LOCATION_REFERENCE`), showing natural Rembrandt-style cheek shadow depth on their own face while explaining why turning 45 degrees to a single window beats expensive ring lights.

## Creative Objective

Prove lighting mastery visually using `@PERSON_REFERENCE`'s own window-lit face.

## Why This Concept Works

'Free window light beats a \$100 ring light' is a classic creator-education winner.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` gestures lightly toward the soft diffused window light at camera-left while saying: "Stop buying cheap plastic ring lights that flatten your face—stand 45 degrees next to one window instead."

## Required References

- `@PERSON_REFERENCE`: Artistic, sharp 29-year-old portrait photographer with warm natural skin and expressive eyes.
- `@VOICE_REFERENCE`: Inspiring, clear photography-mentor voice sample.
- `@OUTFIT_REFERENCE`: Soft matte-black crew-neck tee.
- `@LOCATION_REFERENCE`: Minimalist sunlit loft studio with tall frosted window at camera-left and soft-focus charcoal plaster wall behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Artistic, sharp 29-year-old portrait photographer with warm natural skin and expressive eyes)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit loft studio with tall frosted window at camera-left and soft-focus charcoal plaster wall behind)
- **Props / Products Required:** `@OUTFIT_REFERENCE` (Soft matte-black crew-neck tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot angled 45 degrees to the left window. `@PERSON_REFERENCE` gestures lightly toward the window light and delivers the flat-ring-light hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds steady in the sculptural window light and delivers the dimensional-shadow payoff.

## Main Production Prompt

### A. Video Objective
Prove lighting mastery visually using `@PERSON_REFERENCE`'s own window-lit face.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Artistic, sharp 29-year-old portrait photographer with warm natural skin and expressive eyes.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit loft studio with tall frosted window at camera-left and soft-focus charcoal plaster wall behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.2 studio bokeh.

### F. Lighting
Directional soft window daylight from camera-left (45-degree Rembrandt key) with gentle natural shadow falloff on camera-right.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot angled 45 degrees to the left window. `@PERSON_REFERENCE` gestures lightly toward the window light and delivers the flat-ring-light hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds steady in the sculptural window light and delivers the dimensional-shadow payoff.

### H. Audio
"Stop buying cheap plastic ring lights that flatten your face—stand 45 degrees next to one window instead. Soft falloff, crisp catchlights, zero glare."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, harsh blown-out window glare, studio softboxes appearing in frame, or lip-sync drift.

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
