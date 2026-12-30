# SE-045: The MIL-STD Rugged Smartphone Dust-to-Faucet Rinse

Category: Smartphone and Electronics Advertisements
Subcategory: Rugged & Field Smartphones
Concept ID: SE-045
Target Audience: Field engineers, builders, and outdoor workers aged 24–55
Recommended Platform: YouTube Shorts / TikTok / Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a stainless workshop sink (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` holds a dust-coated rugged smartphone (`@PRODUCT_REFERENCE`) directly under a strong stream of clear faucet water, washing every speck away cleanly.

## Creative Objective

Prove real-world IP69K dust-and-washdown durability in one visceral shot.

## Why This Concept Works

Washing concrete dust off a phone under a running tap is instant, undeniable durability proof.

## Visual Hook

Dry fine concrete dust coats an armored smartphone—then gets blasted clean under a cold stainless utility faucet.

## Required References

- `@PERSON_REFERENCE`: Field worker's hands (`@PERSON_REFERENCE`) with realistic skin texture and rolled denim work-shirt cuffs.
- `@PRODUCT_REFERENCE`: Armored matte-olive & rubberized-black rugged smartphone (`@PRODUCT_REFERENCE`) with recessed corner bumpers and unlit dark screen.
- `@LOCATION_REFERENCE`: Workshop stainless-steel utility sink (`@LOCATION_REFERENCE`) under crisp overhead shop daylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Field worker's hands (`@PERSON_REFERENCE`) with realistic skin texture and rolled denim work-shirt cuffs)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Workshop stainless-steel utility sink (`@LOCATION_REFERENCE`) under crisp overhead shop daylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Armored matte-olive & rubberized-black rugged smartphone (`@PRODUCT_REFERENCE`) with recessed corner bumpers and unlit dark screen)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium close-up as `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` coated in fine pale workshop dust above the stainless sink and turns on the faucet.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear rushing tap water cascades over `@PRODUCT_REFERENCE`, rinsing away dust cleanly to reveal pristine matte-olive armor.

## Main Production Prompt

### A. Video Objective
Prove real-world IP69K dust-and-washdown durability in one visceral shot.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Field worker's hands (`@PERSON_REFERENCE`) with realistic skin texture and rolled denim work-shirt cuffs interacting naturally with Armored matte-olive & rubberized-black rugged smartphone (`@PRODUCT_REFERENCE`) with recessed corner bumpers and unlit dark screen.

### D. Environment, Physical Geography & Prop Continuity
Workshop stainless-steel utility sink (`@LOCATION_REFERENCE`) under crisp overhead shop daylight. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at 24fps, crisp shutter capturing clear water splash droplets.

### F. Lighting
Bright cool overhead shop light (5600K) making water streams and wet rubberized bumpers gleam.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium close-up as `@PERSON_REFERENCE` holds `@PRODUCT_REFERENCE` coated in fine pale workshop dust above the stainless sink and turns on the faucet.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear rushing tap water cascades over `@PRODUCT_REFERENCE`, rinsing away dust cleanly to reveal pristine matte-olive armor.

### H. Audio
Crisp faucet valve squeak, rushing clear water splashing over rubber/glass, and clean workshop ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled glowing screen UI underwater, deformed bumpers, extra fingers, or muddy ink smears.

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
