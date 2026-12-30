# FC-021: The Fine-Gauge Merino Knit Travel Hoodie Studio Zip

Category: Fashion and Clothing Advertisements
Subcategory: Elevated Essentials & Travelwear
Concept ID: FC-021
Target Audience: Frequent flyers and smart-casual buyers aged 24–50
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in a sunlit architectural lounge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` zips up a tailored fine-gauge charcoal merino hoodie (`@PRODUCT_REFERENCE`) smoothly to mid-chest, showing crisp drape with zero fleece bulk.

## Creative Objective

Differentiate refined merino knitwear from sloppy sweatshirt fleece.

## Why This Concept Works

Showing fine-gauge drape and smooth gunmetal zipper glide immediately justifies luxury basics pricing.

## Visual Hook

Close-up of a sleek gunmetal zipper gliding effortlessly up fine-gauge charcoal merino wool—elevating the hoodie into tailored travelwear.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) wearing a clean white crew tee and tailored charcoal travel trousers.
- `@PRODUCT_REFERENCE`: Ultra-fine-gauge charcoal Australian merino-wool zip hoodie (`@PRODUCT_REFERENCE`) with sleek matte-gunmetal Riri zipper and zero bulky kangaroo pouch.
- `@LOCATION_REFERENCE`: Sunlit minimalist oak-and-travertine architectural lounge (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) wearing a clean white crew tee and tailored charcoal travel trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist oak-and-travertine architectural lounge (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Ultra-fine-gauge charcoal Australian merino-wool zip hoodie (`@PRODUCT_REFERENCE`) with sleek matte-gunmetal Riri zipper and zero bulky kangaroo pouch)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` grips the matte-gunmetal pull tab at the waist of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the zipper glides smoothly upward to mid-chest as the tailored merino shoulders settle cleanly.

## Main Production Prompt

### A. Video Objective
Differentiate refined merino knitwear from sloppy sweatshirt fleece.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) wearing a clean white crew tee and tailored charcoal travel trousers wearing/styling Ultra-fine-gauge charcoal Australian merino-wool zip hoodie (`@PRODUCT_REFERENCE`) with sleek matte-gunmetal Riri zipper and zero bulky kangaroo pouch.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist oak-and-travertine architectural lounge (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at chest height, 24fps, slight smooth push-in.

### F. Lighting
Soft natural lounge daylight (5200K) grazing fine merino knit ribs and matte gunmetal teeth.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` grips the matte-gunmetal pull tab at the waist of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the zipper glides smoothly upward to mid-chest as the tailored merino shoulders settle cleanly.

### H. Audio
Silky precision metal zipper zip-up whisper and quiet architectural lounge stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid fuzzy pilling sweatshirt fleece, wavy crooked zipper track, extra drawstrings, or distorted hands.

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
