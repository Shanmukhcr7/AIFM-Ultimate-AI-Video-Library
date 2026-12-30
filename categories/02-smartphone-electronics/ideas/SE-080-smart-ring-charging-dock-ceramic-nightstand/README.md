# SE-080: The Pebble Ceramic Smart Ring Dock Evening Drop

Category: Smartphone and Electronics Advertisements
Subcategory: Wearables & Health Tech
Concept ID: SE-080
Target Audience: Minimalist wearable buyers and wellness trackers aged 24–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Beside a warm alabaster night lamp (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slips a brushed-titanium smart ring off their finger and drops it cleanly onto the center post of a matte-basalt pebble charging dock (`@PRODUCT_REFERENCE`).

## Creative Objective

Make smart-ring charging feel like placing jewelry on a sculptural bedside stone.

## Why This Concept Works

Turning charging into a calm two-second tactile ritual reinforces daily habit retention.

## Visual Hook

Fingertips slide a slim titanium smart ring effortlessly onto a sculpted matte-basalt pebble dock before sleep.

## Required References

- `@PERSON_REFERENCE`: Wearer's hand (`@PERSON_REFERENCE`) wearing a soft cream linen shirt cuff.
- `@PRODUCT_REFERENCE`: Sculpted matte-basalt pebble charging dock (`@PRODUCT_REFERENCE`) cradling a brushed-titanium smart ring cleanly on its center aluminum post.
- `@LOCATION_REFERENCE`: Warm walnut bedside table (`@LOCATION_REFERENCE`) beside a softly glowing alabaster night lamp.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Wearer's hand (`@PERSON_REFERENCE`) wearing a soft cream linen shirt cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm walnut bedside table (`@LOCATION_REFERENCE`) beside a softly glowing alabaster night lamp)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sculpted matte-basalt pebble charging dock (`@PRODUCT_REFERENCE`) cradling a brushed-titanium smart ring cleanly on its center aluminum post)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` slides the titanium ring gently down onto the center post of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a tiny pinpoint warm-white LED breathes once at the base of `@PRODUCT_REFERENCE` as the hand withdraws calmly.

## Main Production Prompt

### A. Video Objective
Make smart-ring charging feel like placing jewelry on a sculptural bedside stone.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Wearer's hand (`@PERSON_REFERENCE`) wearing a soft cream linen shirt cuff interacting naturally with Sculpted matte-basalt pebble charging dock (`@PRODUCT_REFERENCE`) cradling a brushed-titanium smart ring cleanly on its center aluminum post.

### D. Environment, Physical Geography & Prop Continuity
Warm walnut bedside table (`@LOCATION_REFERENCE`) beside a softly glowing alabaster night lamp. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at 24fps, warm intimate depth of field.

### F. Lighting
Warm 2800K alabaster bedside lamp key + soft shadow wrap on matte basalt stone.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` slides the titanium ring gently down onto the center post of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, a tiny pinpoint warm-white LED breathes once at the base of `@PRODUCT_REFERENCE` as the hand withdraws calmly.

### H. Audio
Soft metallic-on-ceramic ring settle tap and quiet nighttime bedroom stillness. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid oversized bulky ring, harsh blinking neon base, tangled white cables, or distorted fingers.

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
