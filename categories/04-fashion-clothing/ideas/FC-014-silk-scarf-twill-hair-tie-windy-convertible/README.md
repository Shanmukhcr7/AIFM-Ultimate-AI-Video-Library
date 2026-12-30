# FC-014: The Printed Silk-Twill Foulard Scarf Balcony Knot

Category: Fashion and Clothing Advertisements
Subcategory: Silk Accessories & Resortwear
Concept ID: FC-014
Target Audience: Luxury accessory buyers and resort travelers aged 24–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing on a golden-hour stone balcony (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` drapes a geometric terracotta-and-ivory silk scarf (`@PRODUCT_REFERENCE`) smoothly around her neck and ties one effortless loose knot.

## Creative Objective

Show silk-twill color vibrancy, hand-rolled edge craft, and effortless styling.

## Why This Concept Works

Watching a colorful silk foulard knot smoothly in golden evening air feels timeless and effortless.

## Visual Hook

Fingertips drape a vibrant terracotta-and-ivory silk twill scarf lightly over shoulders—catching golden hill breeze on hand-rolled edges.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing clean cream linen sundress and gold hoop earrings.
- `@PRODUCT_REFERENCE`: Hand-rolled 90cm square geometric terracotta-and-ivory Italian silk twill scarf (`@PRODUCT_REFERENCE`) with crisp hand-stitched hem.
- `@LOCATION_REFERENCE`: Sunlit terracotta stone balcony overlooking cypress hills at golden hour (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing clean cream linen sundress and gold hoop earrings)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit terracotta stone balcony overlooking cypress hills at golden hour (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-rolled 90cm square geometric terracotta-and-ivory Italian silk twill scarf (`@PRODUCT_REFERENCE`) with crisp hand-stitched hem)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium close-up 50mm shot as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` gently around her shoulders in soft evening breeze.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` ties one relaxed asymmetrical knot at the collarbone as the silk tails flutter softly.

## Main Production Prompt

### A. Video Objective
Show silk-twill color vibrancy, hand-rolled edge craft, and effortless styling.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing clean cream linen sundress and gold hoop earrings wearing/styling Hand-rolled 90cm square geometric terracotta-and-ivory Italian silk twill scarf (`@PRODUCT_REFERENCE`) with crisp hand-stitched hem.

### D. Environment, Physical Geography & Prop Continuity
Sunlit terracotta stone balcony overlooking cypress hills at golden hour (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema portrait prime at chest-to-face framing, 24fps.

### F. Lighting
Warm 4100K golden-hour hillside sunlight catching silk twill sheen.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium close-up 50mm shot as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` gently around her shoulders in soft evening breeze.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` ties one relaxed asymmetrical knot at the collarbone as the silk tails flutter softly.

### H. Audio
Delicate crisp silk twill rustle and quiet warm countryside evening breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff paper-like scarf, melting garbled print faces, extra hands, or distorted earrings.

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
