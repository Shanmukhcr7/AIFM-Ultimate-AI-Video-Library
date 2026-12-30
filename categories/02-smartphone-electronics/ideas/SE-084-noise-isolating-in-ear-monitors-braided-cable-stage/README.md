# SE-084: The Resin-Shell Custom In-Ear Monitors Backstage Fit

Category: Smartphone and Electronics Advertisements
Subcategory: Pro Audio & Musicians
Concept ID: SE-084
Target Audience: Musicians, sound engineers, and audiophiles aged 20–45
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In a moody backstage corridor (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` seats a sculpted translucent smoked-amber in-ear monitor (`@PRODUCT_REFERENCE`) cleanly into their ear and hooks the silver braided memory wire smoothly behind.

## Creative Objective

Highlight acoustic isolation craft and pro-musician stage readiness.

## Why This Concept Works

Watching translucent acoustic shells catch warm backstage tungsten light feels authentically pro-audio.

## Visual Hook

Macro close-up of translucent smoked-amber IEM shells twisting cleanly into the ear canal before a quiet backstage breath.

## Required References

- `@PERSON_REFERENCE`: Touring musician (`@PERSON_REFERENCE`) wearing a clean black leather jacket over a charcoal tee.
- `@PRODUCT_REFERENCE`: Sculpted smoked-amber translucent resin multi-driver in-ear monitors (`@PRODUCT_REFERENCE`) with silver braided over-ear memory cable.
- `@LOCATION_REFERENCE`: Moody backstage concert corridor (`@LOCATION_REFERENCE`) lit by warm amber tungsten bulbs and blurred stage glow behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Touring musician (`@PERSON_REFERENCE`) wearing a clean black leather jacket over a charcoal tee)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Moody backstage concert corridor (`@LOCATION_REFERENCE`) lit by warm amber tungsten bulbs and blurred stage glow behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted smoked-amber translucent resin multi-driver in-ear monitors (`@PRODUCT_REFERENCE`) with silver braided over-ear memory cable)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` guides `@PRODUCT_REFERENCE` smoothly into the ear with the silver braided wire curved cleanly above.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses `@PRODUCT_REFERENCE` gently flush for acoustic seal, takes a calm focused breath, and turns slightly toward the stage.

## Main Production Prompt

### A. Video Objective
Highlight acoustic isolation craft and pro-musician stage readiness.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Touring musician (`@PERSON_REFERENCE`) wearing a clean black leather jacket over a charcoal tee interacting naturally with Sculpted smoked-amber translucent resin multi-driver in-ear monitors (`@PRODUCT_REFERENCE`) with silver braided over-ear memory cable.

### D. Environment, Physical Geography & Prop Continuity
Moody backstage concert corridor (`@LOCATION_REFERENCE`) lit by warm amber tungsten bulbs and blurred stage glow behind. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 24fps, tight ear-and-jawline three-quarter portrait framing.

### F. Lighting
Warm 3000K backstage tungsten bulb key + subtle cool blue stage-door spill.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` guides `@PRODUCT_REFERENCE` smoothly into the ear with the silver braided wire curved cleanly above.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses `@PRODUCT_REFERENCE` gently flush for acoustic seal, takes a calm focused breath, and turns slightly toward the stage.

### H. Audio
Subtle ambient backstage murmur muffling noticeably as the ear monitor seals cleanly, leaving calm focused breath. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid deformed ear anatomy, tangled messy wires, extra earpieces, or plastic toy reflections.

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
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
