# FC-031: The Ivory Embroidered Linen Kaftan Poolside Drift

Category: Fashion and Clothing Advertisements
Subcategory: Resortwear & Vacation Fashion
Concept ID: FC-031
Target Audience: Resort travelers and summer boutique shoppers aged 24–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking unhurriedly beside shimmering turquoise water (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lets wide kimono sleeves of an ivory embroidered linen kaftan (`@PRODUCT_REFERENCE`) billow effortlessly in warm coastal breeze.

## Creative Objective

Sell weightless sun-drenched resort airflow and artisanal tonal embroidery.

## Why This Concept Works

Backlit sheer linen billowing beside turquoise water creates instant vacation aspiration.

## Visual Hook

Luminous afternoon poolside light filters gently through breezy ivory linen and delicate geometric embroidery in coastal wind.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) wearing minimal leather slides and woven straw sun hat resting lightly on back.
- `@PRODUCT_REFERENCE`: Breezy ivory sheer-linen resort kaftan (`@PRODUCT_REFERENCE`) accented with delicate tonal sand geometric embroidery along the V-neckline and wide kimono sleeves.
- `@LOCATION_REFERENCE`: Sunlit whitewashed Santorini-style limestone poolside terrace (`@LOCATION_REFERENCE`) beside shimmering turquoise water.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) wearing minimal leather slides and woven straw sun hat resting lightly on back)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit whitewashed Santorini-style limestone poolside terrace (`@LOCATION_REFERENCE`) beside shimmering turquoise water)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Breezy ivory sheer-linen resort kaftan (`@PRODUCT_REFERENCE`) accented with delicate tonal sand geometric embroidery along the V-neckline and wide kimono sleeves)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` strolls calmly beside the turquoise pool edge with wide linen sleeves catching breeze.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently at the limestone terrace corner, gazing calmly toward the sunlit sea horizon.

## Main Production Prompt

### A. Video Objective
Sell weightless sun-drenched resort airflow and artisanal tonal embroidery.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) wearing minimal leather slides and woven straw sun hat resting lightly on back wearing/styling Breezy ivory sheer-linen resort kaftan (`@PRODUCT_REFERENCE`) accented with delicate tonal sand geometric embroidery along the V-neckline and wide kimono sleeves.

### D. Environment, Physical Geography & Prop Continuity
Sunlit whitewashed Santorini-style limestone poolside terrace (`@LOCATION_REFERENCE`) beside shimmering turquoise water. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking shot moving gently alongside the poolside steps, 24fps.

### F. Lighting
Bright golden late-afternoon resort sun (4500K) backlighting sheer ivory linen and water caustics.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` strolls calmly beside the turquoise pool edge with wide linen sleeves catching breeze.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently at the limestone terrace corner, gazing calmly toward the sunlit sea horizon.

### H. Audio
Soft billowing linen whisper, gentle turquoise pool water lap, and warm coastal breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff opaque canvas, garbled crooked embroidery text, extra sleeves, or distorted face.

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
