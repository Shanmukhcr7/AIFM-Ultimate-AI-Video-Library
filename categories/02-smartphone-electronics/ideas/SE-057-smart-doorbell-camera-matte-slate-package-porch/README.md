# SE-057: The Matte-Slate Video Doorbell Rain-Bead Lens

Category: Smartphone and Electronics Advertisements
Subcategory: Smart Home Security
Concept ID: SE-057
Target Audience: Homeowners and apartment dwellers aged 26–55
Recommended Platform: YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Mounted flush onto modern dark-cedar trim (`@LOCATION_REFERENCE`), a matte-slate smart video doorbell (`@PRODUCT_REFERENCE`) catches soft morning rain mist across its chamfered aluminum shell while its lower button ring glows warmly.

## Creative Objective

Communicate weatherproof durability and understated architectural curb appeal.

## Why This Concept Works

Showing real rain mist beading around a refined aluminum doorbell builds confidence in outdoor longevity.

## Visual Hook

Fine raindrops bead cleanly off a recessed sapphire doorbell optic while its warm ring button glows softly under a cedar porch.

## Required References

- `@PRODUCT_REFERENCE`: Vertical chamfered matte-slate aluminum smart video doorbell (`@PRODUCT_REFERENCE`) with sapphire glass wide-angle lens dome and subtle backlit ring button.
- `@LOCATION_REFERENCE`: Modern dark-cedar front door trim during a gentle silver morning rain shower (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Modern dark-cedar front door trim during a gentle silver morning rain shower (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Vertical chamfered matte-slate aluminum smart video doorbell (`@PRODUCT_REFERENCE`) with sapphire glass wide-angle lens dome and subtle backlit ring button)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 85mm push-in across wet cedar grain toward `@PRODUCT_REFERENCE` as tiny raindrops glisten on the chamfered aluminum edge.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the sapphire camera glass stays crystal clear as a droplet rolls cleanly past the edge and the soft button ring pulses gently once.

## Main Production Prompt

### A. Video Objective
Communicate weatherproof durability and understated architectural curb appeal.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Vertical chamfered matte-slate aluminum smart video doorbell (`@PRODUCT_REFERENCE`) with sapphire glass wide-angle lens dome and subtle backlit ring button.

### D. Environment, Physical Geography & Prop Continuity
Modern dark-cedar front door trim during a gentle silver morning rain shower (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime on locked slider, 24fps, subtle slow push-in.

### F. Lighting
Cool overcast rainy morning ambient (6000K) + warm 3000K porch overhang bounce and subtle button halo.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 85mm push-in across wet cedar grain toward `@PRODUCT_REFERENCE` as tiny raindrops glisten on the chamfered aluminum edge.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the sapphire camera glass stays crystal clear as a droplet rolls cleanly past the edge and the soft button ring pulses gently once.

### H. Audio
Gentle steady porch rain patter and crisp distant morning ambiance. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid fogged cloudy camera glass, crooked mounting plate, garbled brand text, or strobing button LED.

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
