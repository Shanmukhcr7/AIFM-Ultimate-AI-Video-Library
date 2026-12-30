# AI-097: The Virtual Minimalist Traveler 1-Carry-On Packing Rule

Category: AI Influencer Content
Subcategory: Travel & Minimalist Personas
Concept ID: AI-097
Target Audience: Budget flyers and carry-on-only travelers aged 20–48
Recommended Platform: TikTok / Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI minimalist-traveler persona (`@PERSON_REFERENCE`) stands in a bright bedroom beside a sleek closed matte-olive polycarbonate carry-on suitcase (`@PRODUCT_REFERENCE`, standing upright beside them at lower-right), sharing the '5-4-3-2-1' packing formula for 10 days in Europe with zero checked bags.

## Creative Objective

Establish smart, stress-free carry-on authority for `@PERSON_REFERENCE`.

## Why This Concept Works

Airline baggage fees and lost luggage make 'carry-on only' formulas huge save-magnets.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` taps the top telescopic handle of `@PRODUCT_REFERENCE` lightly once while saying: "Never check a suitcase for a ten-day trip again—memorize the 5-4-3-2-1 packing rule."

## Required References

- `@PERSON_REFERENCE`: Poised, worldly 28-year-old minimalist traveler with neat hair and confident smile.
- `@VOICE_REFERENCE`: Upbeat, practical travel-creator voice sample.
- `@PRODUCT_REFERENCE`: Closed matte-olive hardshell polycarbonate carry-on spinner suitcase standing upright at lower-right.
- `@OUTFIT_REFERENCE`: Soft charcoal merino travel sweater and dark tailored trousers.
- `@LOCATION_REFERENCE`: Bright minimalist bedroom with clean plaster wall and morning window daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Poised, worldly 28-year-old minimalist traveler with neat hair and confident smile)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Bright minimalist bedroom with clean plaster wall and morning window daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Closed matte-olive hardshell polycarbonate carry-on spinner suitcase standing upright at lower-right); `@OUTFIT_REFERENCE` (Soft charcoal merino travel sweater and dark tailored trousers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot beside the upright carry-on. `@PERSON_REFERENCE` taps the closed suitcase handle lightly once and delivers the no-checked-bag hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly open-palm and delivers the 5-tops-4-bottoms payoff.

## Main Production Prompt

### A. Video Objective
Establish smart, stress-free carry-on authority for `@PERSON_REFERENCE`.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Poised, worldly 28-year-old minimalist traveler with neat hair and confident smile.

### D. Environment, Physical Geography & Prop Continuity
Bright minimalist bedroom with clean plaster wall and morning window daylight. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 35mm equivalent lens on a locked tripod, f/2.5 bedroom bokeh.

### F. Lighting
Bright morning window daylight from camera-left highlighting the matte-olive hardshell suitcase.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot beside the upright carry-on. `@PERSON_REFERENCE` taps the closed suitcase handle lightly once and delivers the no-checked-bag hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` gestures lightly open-palm and delivers the 5-tops-4-bottoms payoff.

### H. Audio
"Never check a suitcase for a ten-day trip again—memorize the 5-4-3-2-1 packing rule. Five tops, four bottoms, three layers, two shoes, one carry-on."

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, suitcase rolling away or opening mid-sentence, messy clothes piles, or lip-sync drift.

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
