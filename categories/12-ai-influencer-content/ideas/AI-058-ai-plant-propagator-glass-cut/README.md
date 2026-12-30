# AI-058: The AI Houseplant Propagator Glass-Water Root Cut

Category: AI Influencer Content
Subcategory: Plant Care & Home Personas
Concept ID: AI-058
Target Audience: Indoor plant hobbyists and apartment decorators aged 20–45
Recommended Platform: TikTok / Instagram Reels / Pinterest Watch (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI houseplant-propagator persona (`@PERSON_REFERENCE`) stands in a bright window corner holding a clear glass propagation vase containing one healthy green pothos stem (`@PRODUCT_REFERENCE`, stationary water) at chest-right, explaining why cuttings without a brown root node always rot instead of growing.

## Creative Objective

Build practical, high-save plant-education trust for `@PERSON_REFERENCE` with clean glass refraction.

## Why This Concept Works

'Why your water propagation stem turned to mush' is a classic beginner plant mistake. Keeping the glass vessel steady at chest-right keeps the clear water and single stem crisp.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the clear glass rim of `@PRODUCT_REFERENCE` lightly once while saying: "If your plant cuttings always rot in water instead of growing roots, you're cutting above the wrong spot."

## Required References

- `@PERSON_REFERENCE`: Warm, cheerful 27-year-old plant educator with natural curly hair and friendly smile.
- `@VOICE_REFERENCE`: Friendly, clear plant-educator voice sample.
- `@PRODUCT_REFERENCE`: Clear cylindrical glass propagation vase holding a single healthy green pothos cutting in still water
- `@OUTFIT_REFERENCE`: Soft terracotta cotton apron over a crisp cream ribbed tee.
- `@LOCATION_REFERENCE`: Bright sunlit apartment window nook with soft-focus cream plaster wall behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Warm, cheerful 27-year-old plant educator with natural curly hair and friendly smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright sunlit apartment window nook with soft-focus cream plaster wall behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Clear cylindrical glass propagation vase holding a single healthy green pothos cutting in still water); `@OUTFIT_REFERENCE` (Soft terracotta cotton apron over a crisp cream ribbed tee)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot in the sunlit nook. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the glass rim lightly once while delivering the rotting-stem hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the glass steady and delivers the 'include one brown node' payoff.

## Main Production Prompt

### A. Video Objective
Build practical, high-save plant-education trust for `@PERSON_REFERENCE` with clean glass refraction.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Warm, cheerful 27-year-old plant educator with natural curly hair and friendly smile) wearing `@OUTFIT_REFERENCE` (Soft terracotta cotton apron over a crisp cream ribbed tee). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Bright sunlit apartment window nook with soft-focus cream plaster wall behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent lens on a locked tripod, sharp focus on `@PERSON_REFERENCE` and glass vase.

### F. Lighting
Bright morning window daylight from camera-left refracting cleanly through the clear glass.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot in the sunlit nook. `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` steadily at chest-right, tapping the glass rim lightly once while delivering the rotting-stem hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the glass steady and delivers the 'include one brown node' payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "If your plant cuttings always rot in water instead of growing roots, you're cutting above the wrong spot. Always include one brown node below the leaf—roots sprout in ten days." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, water sloshing or spilling, leaves wilting or morphing, distorted fingers through glass, or lip-sync drift.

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
