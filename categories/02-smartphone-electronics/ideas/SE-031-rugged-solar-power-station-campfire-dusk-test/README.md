# SE-031: The Matte Rugged Portable Power Station Alpine Dusk Setup

Category: Smartphone and Electronics Advertisements
Subcategory: Outdoor Power Tech
Concept ID: SE-031
Target Audience: Overlanders, van-lifers, and mobile outdoor filmmakers aged 24–50
Recommended Platform: YouTube / Instagram Reels (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a misty alpine overlook at twilight (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sets a rugged portable power station (`@PRODUCT_REFERENCE`) firmly onto the camp table, lifts the rubberized cover, and plugs in a field camera charger.

## Creative Objective

Show silent, weather-ready portable power for remote outdoor production.

## Why This Concept Works

Contrasting warm camp light against cool blue alpine dusk creates rugged credibility for outdoor power gear.

## Visual Hook

Warm dusk camp lantern light illuminates rugged matte-charcoal casing as a filmmaker plugs a camera battery charger into the silent outdoor station.

## Required References

- `@PERSON_REFERENCE`: Outdoor filmmaker (`@PERSON_REFERENCE`) wearing a weathered rust canvas field jacket.
- `@PRODUCT_REFERENCE`: Compact rugged matte-charcoal portable LiFePO4 power station (`@PRODUCT_REFERENCE`) with orange anodized carry-handle accents and recessed rubberized port covers.
- `@LOCATION_REFERENCE`: Gravel alpine overlook beside a folded camp table at twilight dusk (`@LOCATION_REFERENCE`) with pine ridges and cool misty peaks behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Outdoor filmmaker (`@PERSON_REFERENCE`) wearing a weathered rust canvas field jacket)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Gravel alpine overlook beside a folded camp table at twilight dusk (`@LOCATION_REFERENCE`) with pine ridges and cool misty peaks behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact rugged matte-charcoal portable LiFePO4 power station (`@PRODUCT_REFERENCE`) with orange anodized carry-handle accents and recessed rubberized port covers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Grounded 35mm medium shot as `@PERSON_REFERENCE` places `@PRODUCT_REFERENCE` firmly onto the weathered camp table against misty alpine ridges.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flips open the rubberized DC port flap cleanly and seats a black power cable into `@PRODUCT_REFERENCE`.

## Main Production Prompt

### A. Video Objective
Show silent, weather-ready portable power for remote outdoor production.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Outdoor filmmaker (`@PERSON_REFERENCE`) wearing a weathered rust canvas field jacket interacting naturally with Compact rugged matte-charcoal portable LiFePO4 power station (`@PRODUCT_REFERENCE`) with orange anodized carry-handle accents and recessed rubberized port covers.

### D. Environment, Physical Geography & Prop Continuity
Gravel alpine overlook beside a folded camp table at twilight dusk (`@LOCATION_REFERENCE`) with pine ridges and cool misty peaks behind. Fixed spatial positions throughout.

### E. Cinematography
35mm cinema lens on tripod/slider at 24fps, grounded medium-wide camp framing.

### F. Lighting
Cool alpine blue-hour sky (6500K) balanced against a warm 3000K camp lantern key off camera-left.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Grounded 35mm medium shot as `@PERSON_REFERENCE` places `@PRODUCT_REFERENCE` firmly onto the weathered camp table against misty alpine ridges.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` flips open the rubberized DC port flap cleanly and seats a black power cable into `@PRODUCT_REFERENCE`.

### H. Audio
Crisp gravel footsteps, solid camp-table thud, rubber flap snap, and quiet evening mountain breeze. No music.

### I. Ending
Clean, stable hero frame holding sharp product geometry and balanced commercial composition.

### J. Negative Instructions & Continuity Lock
Avoid garbled LCD watt numbers, melted orange handles, distorted hands, or flickering lantern light.

## Happy Wan Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with the generated reference sheets.

## Seedance Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\, anchoring Scene 2 to \@PREVIOUS_SCENE_LAST_FRAME\.

## Kling Prompt

Use the universal Scene 1 and Scene 2 prompts in \prompts/scenes/\ with reference binding.

## How to Generate

1. Generate the character/hero sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
2. Generate \@LOCATION_REFERENCE\ using [location-sheet.md](prompts/location/location-sheet.md).
3. Generate Scene 1 using [scene-01.md](prompts/scenes/scene-01.md), extract its final frame as \@PREVIOUS_SCENE_LAST_FRAME\, and generate Scene 2 using [scene-02.md](prompts/scenes/scene-02.md).

## Prompt Engineering Breakdown

- **Formula:** \[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 15 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping \@PREVIOUS_SCENE_LAST_FRAME\ between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
