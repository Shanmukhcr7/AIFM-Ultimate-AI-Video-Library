# FC-082: The Pebble-Sole Cognac Suede Driving Moc Step

Category: Fashion and Clothing Advertisements
Subcategory: Heritage Footwear & Grand Touring
Concept ID: FC-082
Target Audience: Weekend travelers and classic menswear buyers aged 26–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Stepping out onto a sunlit limestone driveway (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` plants supple cognac-suede driving loafers (`@PRODUCT_REFERENCE`) onto warm stone, showcasing hand-stitched apron seams and rubber-pebble heel grip.

## Creative Objective

Highlight flexible moccasin construction and grand-touring heritage.

## Why This Concept Works

Rubber-pebble heel wrap + hand-stitched cognac suede against sand chinos is effortless Italian weekend style.

## Visual Hook

Low sill-level macro—supple cognac-suede driving moccasins step cleanly onto sunlit limestone showing signature heel-wrapping rubber pebbles.

## Required References

- `@PERSON_REFERENCE`: Driver's lower legs (`@PERSON_REFERENCE`) wearing crisp tailored sand cotton chinos.
- `@PRODUCT_REFERENCE`: Hand-stitched cognac-tan supple calf-suede driving moccasin loafers (`@PRODUCT_REFERENCE`) with signature rubber-pebble outsole wrapping the heel.
- `@LOCATION_REFERENCE`: Sunlit limestone driveway beside a classic roadster door sill (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Driver's lower legs (`@PERSON_REFERENCE`) wearing crisp tailored sand cotton chinos)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit limestone driveway beside a classic roadster door sill (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-stitched cognac-tan supple calf-suede driving moccasin loafers (`@PRODUCT_REFERENCE`) with signature rubber-pebble outsole wrapping the heel)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm close-up as `@PRODUCT_REFERENCE` steps smoothly out onto sunlit limestone beside the brushed sill.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer pivots cleanly toward a three-quarter rear angle, highlighting the signature rubber-pebble heel grip.

## Main Production Prompt

### A. Video Objective
Highlight flexible moccasin construction and grand-touring heritage.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Driver's lower legs (`@PERSON_REFERENCE`) wearing crisp tailored sand cotton chinos wearing/styling Hand-stitched cognac-tan supple calf-suede driving moccasin loafers (`@PRODUCT_REFERENCE`) with signature rubber-pebble outsole wrapping the heel.

### D. Environment, Physical Geography & Prop Continuity
Sunlit limestone driveway beside a classic roadster door sill (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm low ground-level cinema lens, 24fps, crisp suede-stitch focus.

### F. Lighting
Warm afternoon sun (4600K) grazing velvety cognac suede and crisp sand chino hems.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm close-up as `@PRODUCT_REFERENCE` steps smoothly out onto sunlit limestone beside the brushed sill.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer pivots cleanly toward a three-quarter rear angle, highlighting the signature rubber-pebble heel grip.

### H. Audio
Soft rubber pebble grip tap on warm limestone, supple suede flex, and quiet afternoon garden breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff clunky dress shoes, melting rubber pebbles, extra feet, or distorted ankles.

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
