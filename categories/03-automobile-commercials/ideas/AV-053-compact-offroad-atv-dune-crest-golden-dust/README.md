# AV-053: The Matte-Desert Side-by-Side Dune Crest Climb

Category: Automobile and Vehicle Commercials
Subcategory: Powersports & Desert UTVs
Concept ID: AV-053
Target Audience: Desert powersports riders and dune explorers aged 20–48
Recommended Platform: TikTok / YouTube Shorts / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Climbing a sweeping golden sand ridge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pilots a matte-tan sport UTV (`@PRODUCT_REFERENCE`) smoothly over the dune crest as golden sand fans cleanly behind the rear tires.

## Creative Objective

Showcase long-travel desert suspension composure and golden-hour powersports freedom.

## Why This Concept Works

Backlit golden sand plumes over crisp dune ridges deliver unmistakable kinetic scale.

## Visual Hook

Long-travel coilover suspension absorbs a razor-sharp sand dune crest cleanly—throwing fine golden sand plumes against sunset light.

## Required References

- `@PERSON_REFERENCE`: Driver (`@PERSON_REFERENCE`) wearing an open-face desert helmet, dust goggles, and slate off-road jersey.
- `@PRODUCT_REFERENCE`: Long-travel matte-desert-tan two-seat sport UTV (`@PRODUCT_REFERENCE`) with tubular roll cage, amber LED roof bar, and paddle sand tires.
- `@LOCATION_REFERENCE`: Sweeping golden sand dunes at late-afternoon sunset (`@LOCATION_REFERENCE`) with razor-sharp wind-carved ridges.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver (`@PERSON_REFERENCE`) wearing an open-face desert helmet, dust goggles, and slate off-road jersey)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sweeping golden sand dunes at late-afternoon sunset (`@LOCATION_REFERENCE`) with razor-sharp wind-carved ridges)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Long-travel matte-desert-tan two-seat sport UTV (`@PRODUCT_REFERENCE`) with tubular roll cage, amber LED roof bar, and paddle sand tires)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm ridge shot as `@PRODUCT_REFERENCE` climbs steadily up the sunlit golden sand slope toward camera.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` crests the ridge smoothly with long-travel suspension soaking the transition as golden sand fans behind.

## Main Production Prompt

### A. Video Objective
Showcase long-travel desert suspension composure and golden-hour powersports freedom.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Driver (`@PERSON_REFERENCE`) wearing an open-face desert helmet, dust goggles, and slate off-road jersey interacting naturally with Long-travel matte-desert-tan two-seat sport UTV (`@PRODUCT_REFERENCE`) with tubular roll cage, amber LED roof bar, and paddle sand tires.

### D. Environment, Physical Geography & Prop Continuity
Sweeping golden sand dunes at late-afternoon sunset (`@LOCATION_REFERENCE`) with razor-sharp wind-carved ridges. Fixed spatial positions throughout.

### E. Cinematography
50mm low ridge-level tripod pan tracking the suspension travel over the crest, 24fps.

### F. Lighting
Warm 3800K golden sunset backlighting crisp airborne sand particles.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm ridge shot as `@PRODUCT_REFERENCE` climbs steadily up the sunlit golden sand slope toward camera.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PRODUCT_REFERENCE` crests the ridge smoothly with long-travel suspension soaking the transition as golden sand fans behind.

### H. Audio
Crisp paddle-tire sand whoosh, deep responsive sport engine pulse, and sweeping desert ridge wind. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crashing flipped buggy, extra roll-cage bars, garbled sponsor stickers, or floating wheels.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and vehicle warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod, tracking rig, or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/vehicle and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & automotive commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
