# FC-063: The Crisp White Cotton-Poplin Wrap Skirt Market Walk

Category: Fashion and Clothing Advertisements
Subcategory: Summer Womenswear
Concept ID: FC-063
Target Audience: Warm-weather casualwear shoppers aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Strolling through a sunlit morning flower market (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` carries a woven market basket while her crisp optic-white cotton-poplin wrap skirt (`@PRODUCT_REFERENCE`) catches warm morning breeze cleanly.

## Creative Objective

Show crisp paper-like cotton-poplin volume and effortless daytime elegance.

## Why This Concept Works

Optic-white crisp poplin moving past colorful morning flower stalls feels timeless and joyful.

## Visual Hook

Crisp optic-white cotton poplin billows smoothly around ankle-length steps past sunlit morning flower stalls.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a ribbed navy tank top and carrying a woven French market basket.
- `@PRODUCT_REFERENCE`: Crisp architectural optic-white cotton-poplin A-line wrap midi skirt (`@PRODUCT_REFERENCE`) with sculptural side waist bow and deep concealed pockets.
- `@LOCATION_REFERENCE`: Sunlit European cobblestone flower market street (`@LOCATION_REFERENCE`) lined with fresh lavender and olive buckets.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a ribbed navy tank top and carrying a woven French market basket)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit European cobblestone flower market street (`@LOCATION_REFERENCE`) lined with fresh lavender and olive buckets)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp architectural optic-white cotton-poplin A-line wrap midi skirt (`@PRODUCT_REFERENCE`) with sculptural side waist bow and deep concealed pockets)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks past fresh flower buckets with `@PRODUCT_REFERENCE` catching crisp morning airflow.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently beside lavender stems, sliding one hand easily into the deep concealed poplin pocket.

## Main Production Prompt

### A. Video Objective
Show crisp paper-like cotton-poplin volume and effortless daytime elegance.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a ribbed navy tank top and carrying a woven French market basket wearing/styling Crisp architectural optic-white cotton-poplin A-line wrap midi skirt (`@PRODUCT_REFERENCE`) with sculptural side waist bow and deep concealed pockets.

### D. Environment, Physical Geography & Prop Continuity
Sunlit European cobblestone flower market street (`@LOCATION_REFERENCE`) lined with fresh lavender and olive buckets. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking backward smoothly at waist-to-ankle height, 24fps.

### F. Lighting
Bright crisp morning market sunlight (5000K) illuminating crisp optic-white cotton folds.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks past fresh flower buckets with `@PRODUCT_REFERENCE` catching crisp morning airflow.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently beside lavender stems, sliding one hand easily into the deep concealed poplin pocket.

### H. Audio
Crisp papery cotton-poplin rustle, gentle woven basket creak, and cheerful quiet morning market murmur. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid limp clingy jersey fabric, dirty yellowed hem, extra hands, or garbled market signs.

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
