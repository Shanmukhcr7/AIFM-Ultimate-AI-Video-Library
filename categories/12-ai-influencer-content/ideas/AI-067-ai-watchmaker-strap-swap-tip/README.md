# AI-067: The AI Vintage-Watchmaker Quick-Release Strap Swap Tip

Category: AI Influencer Content
Subcategory: Luxury & Collector Personas
Concept ID: AI-067
Target Audience: Watch enthusiasts and style-conscious professionals aged 24–55
Recommended Platform: Instagram Reels / YouTube Shorts / TikTok (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

A recurring AI horology/watchmaker persona (`@PERSON_REFERENCE`) sits at a warm walnut desk holding a classic brushed-steel watch on a rich tan leather strap (`@PRODUCT_REFERENCE`, resting cleanly across their palm at chest-right), sharing how swapping from a steel bracelet to tan leather makes one watch feel like three.

## Creative Objective

Reinforce refined watch-collector authority for `@PERSON_REFERENCE` with crisp leather and steel detail.

## Why This Concept Works

'One watch, three completely different looks' is an accessible luxury-style hack. Holding the watch flat on an open palm avoids tiny spring-bar tool poking glitches.

## Visual Hook

At 0.5 seconds, `@PERSON_REFERENCE` lightly touches the stitched tan leather strap of `@PRODUCT_REFERENCE` on their palm while saying: "Before you spend thousands buying a second dress watch, swap the strap on the one you already own."

## Required References

- `@PERSON_REFERENCE`: Refined, knowledgeable 38-year-old watchmaker with silver-rimmed glasses and composed expression.
- `@VOICE_REFERENCE`: Calm, cultured horology-expert voice sample.
- `@PRODUCT_REFERENCE`: Classic 38mm brushed-steel wristwatch fitted on a warm stitched tan leather strap resting flat on palm
- `@OUTFIT_REFERENCE`: Soft charcoal merino cardigan over a crisp white Oxford shirt.
- `@LOCATION_REFERENCE`: Warm walnut watchmaker's study with soft-focus dark bookshelves and a steady brass desk lamp behind.

## Expected Production Requirements

- 9:16 vertical frame (1080x1920), 24fps natural motion
- Generate `@PERSON_REFERENCE` and `@LOCATION_REFERENCE` first from the `prompts/` folder
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve identity and lighting

## Production Assets Summary

- **Characters Required:** 1 primary on-camera character (`@PERSON_REFERENCE` — Refined, knowledgeable 38-year-old watchmaker with silver-rimmed glasses and composed expression)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut watchmaker's study with soft-focus dark bookshelves and a steady brass desk lamp behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic 38mm brushed-steel wristwatch fitted on a warm stitched tan leather strap resting flat on palm); `@OUTFIT_REFERENCE` (Soft charcoal merino cardigan over a crisp white Oxford shirt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–8s, Scene 2: 8–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–8s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (8–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–8s):** Medium chest-up shot at the walnut desk. `@PERSON_REFERENCE` cradles `@PRODUCT_REFERENCE` flat on their left palm at chest-right, touching the tan leather strap lightly once while delivering the second-watch hook.
- **Scene 2 (8–15s):** Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the watch steady and delivers the quick-release-pin payoff.

## Main Production Prompt

### A. Video Objective
Reinforce refined watch-collector authority for `@PERSON_REFERENCE` with crisp leather and steel detail.

### B. Visual Style
Photorealistic 24fps creator reel, 9:16 vertical framing, natural skin pores, realistic textile weave, restrained commercial grading.

### C. Subject Description & Acting Task
`@PERSON_REFERENCE` (Refined, knowledgeable 38-year-old watchmaker with silver-rimmed glasses and composed expression) wearing `@OUTFIT_REFERENCE` (Soft charcoal merino cardigan over a crisp white Oxford shirt). Natural, grounded eye contact and deliberate gestures.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut watchmaker's study with soft-focus dark bookshelves and a steady brass desk lamp behind. Fixed spatial positions throughout.

### E. Cinematography
Eye-level 50mm equivalent portrait lens on a locked tripod, f/2.4 study bokeh.

### F. Lighting
Soft window key light from camera-left balanced by warm brass lamp rim light from behind.

### G. Motion, Physics & Action Timing
- 0–8s: Medium chest-up shot at the walnut desk. `@PERSON_REFERENCE` cradles `@PRODUCT_REFERENCE` flat on their left palm at chest-right, touching the tan leather strap lightly once while delivering the second-watch hook.
- 8–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` holds the watch steady and delivers the quick-release-pin payoff.

### H. Audio
Close-mic dialogue in `@VOICE_REFERENCE`: "Before you spend thousands buying a second dress watch, swap the strap on the one you already own. Quick-release tan leather turns a sport watch into evening wear in ten seconds." Quiet room tone; no music.

### I. Ending
Final frame holds `@PERSON_REFERENCE` poised and confident with clean headroom.

### J. Negative Instructions & Continuity Lock
Avoid facial identity drift, watch hands spinning erratically, tiny metal tools bending, glasses warping, or lip-sync drift.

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
