# BS-058: The Ultra-Soft Organic Bamboo Face Cloth Pat Dry

Category: Beauty and Skincare Advertisements
Subcategory: Gentle Cleansing & Skin Barrier
Concept ID: BS-058
Target Audience: Acne-prone & sensitive-skin buyers aged 16–42
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit bathroom basin (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` folds a cloud-soft organic bamboo facial cloth (`@PRODUCT_REFERENCE`) cleanly over both hands and pats damp skin gently dry without rubbing.

## Creative Objective

Teach barrier-friendly pat-drying habits alongside ultra-soft bamboo textiles.

## Why This Concept Works

Skincare education ('pat, don't rub') builds instant credibility and high shares.

## Visual Hook

Never rub damp skin—gently press cloud-soft organic bamboo fiber across fresh cheeks to lock barrier hydration.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with fresh damp dewy morning skin.
- `@PRODUCT_REFERENCE`: Cloud-soft single-use or washable unbleached organic bamboo-fiber facial towel (`@PRODUCT_REFERENCE`) patted gently onto damp cheeks.
- `@LOCATION_REFERENCE`: Sunlit minimalist bathroom basin (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with fresh damp dewy morning skin)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist bathroom basin (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Cloud-soft single-use or washable unbleached organic bamboo-fiber facial towel (`@PRODUCT_REFERENCE`) patted gently onto damp cheeks)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Clean 50mm close-up of `@PERSON_REFERENCE` with fresh water droplets glistening on her cheeks.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses `@PRODUCT_REFERENCE` softly against her cheeks in two calm patting motions.

## Main Production Prompt

### A. Video Objective
Teach barrier-friendly pat-drying habits alongside ultra-soft bamboo textiles.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with fresh damp dewy morning skin applying/demonstrating Cloud-soft single-use or washable unbleached organic bamboo-fiber facial towel (`@PRODUCT_REFERENCE`) patted gently onto damp cheeks.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist bathroom basin (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at face height, 24fps.

### F. Lighting
Bright clean morning window daylight (5100K) catching fine water droplets on damp skin.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Clean 50mm close-up of `@PERSON_REFERENCE` with fresh water droplets glistening on her cheeks.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses `@PRODUCT_REFERENCE` softly against her cheeks in two calm patting motions.

### H. Audio
Soft plush damp bamboo cloth press and serene quiet morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh rough bath towel scrubbing, red irritated skin, extra hands, or blurred skin filter.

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

- **Formula:** `[CHARACTER/PRODUCT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking natural skin texture, pore detail, and packaging geometry before video generation prevents plastic skin smoothing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 8 seconds
- **Camera Motion:** Locked macro tripod or smooth precision slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/product and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form clean-beauty & skincare commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
