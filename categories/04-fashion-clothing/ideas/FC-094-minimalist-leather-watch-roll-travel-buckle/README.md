# FC-094: The Pebble-Leather Watch Roll & Sunglass Valet Pack

Category: Fashion and Clothing Advertisements
Subcategory: Luxury Travel Accessories
Concept ID: FC-094
Target Audience: Collectors and frequent travelers aged 26–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

On a sunlit walnut hotel desk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides a soft suede pillow holding a classic watch cleanly into a British-tan pebble-leather travel roll (`@PRODUCT_REFERENCE`) and snaps the structured flap shut.

## Creative Objective

Show protective suede-lined luxury travel organization.

## Why This Concept Works

Collector-grade leather travel rolls make high-converting gifts and travel-prep Reels.

## Visual Hook

Fingertips press twin hidden brass snaps shut on a suede-lined British-tan leather roll—protecting heirlooms in transit.

## Required References

- `@PERSON_REFERENCE`: Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy merino cuff.
- `@PRODUCT_REFERENCE`: Hand-stitched British-tan pebble-leather hexagonal watch & eyewear travel roll (`@PRODUCT_REFERENCE`) with soft suede lining and hidden brass snaps.
- `@LOCATION_REFERENCE`: Sunlit walnut boutique hotel desk (`@LOCATION_REFERENCE`) beside a packed canvas weekender.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy merino cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit walnut boutique hotel desk (`@LOCATION_REFERENCE`) beside a packed canvas weekender)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-stitched British-tan pebble-leather hexagonal watch & eyewear travel roll (`@PRODUCT_REFERENCE`) with soft suede lining and hidden brass snaps)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` snaps the suede watch cushion cleanly onto the inner rail of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the structured pebble-leather flap smoothly over and clicks both brass snaps shut.

## Main Production Prompt

### A. Video Objective
Show protective suede-lined luxury travel organization.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler's hands (`@PERSON_REFERENCE`) wearing a clean navy merino cuff wearing/styling Hand-stitched British-tan pebble-leather hexagonal watch & eyewear travel roll (`@PRODUCT_REFERENCE`) with soft suede lining and hidden brass snaps.

### D. Environment, Physical Geography & Prop Continuity
Sunlit walnut boutique hotel desk (`@LOCATION_REFERENCE`) beside a packed canvas weekender. Fixed spatial positions throughout.

### E. Cinematography
85mm tabletop prime pushing gently closer, 24fps.

### F. Lighting
Warm crisp morning window light (4800K) grazing pebbled tan leather and soft beige suede.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` snaps the suede watch cushion cleanly onto the inner rail of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` folds the structured pebble-leather flap smoothly over and clicks both brass snaps shut.

### H. Audio
Crisp concealed brass snap-snap clicks, soft suede cushion brush, and quiet room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid floppy thin pouch, garbled watch dial numbers, extra snaps, or distorted fingers.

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

- **Formula:** `[CHARACTER/GARMENT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking garment drape, weave texture, and talent likeness before video generation prevents fabric morphing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Gimbal tracking or smooth motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/garment and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across seasonal lookbook variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form editorial fashion & luxury apparel commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
