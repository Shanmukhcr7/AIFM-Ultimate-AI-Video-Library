# BS-069: The Neroli & White-Tea Botanical Body Mist Spritz

Category: Beauty and Skincare Advertisements
Subcategory: Clean Fragrance & Body Mist
Concept ID: BS-069
Target Audience: Fresh-scent shoppers aged 18–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside swaying balcony curtains (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` sprays two crisp mists of neroli-and-white-tea botanical body mist (`@PRODUCT_REFERENCE`) lightly across her collarbone and linen shirt.

## Creative Objective

Convey crisp Mediterranean botanical freshness in light airy motion.

## Why This Concept Works

Swaying linen + sunlit mist spray communicates fresh clean fragrance immediately.

## Visual Hook

Morning balcony sunbeams catch a crisp cool neroli-and-white-tea mist cloud drifting softly across airy white linen.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing an airy white linen shirt beside open balcony curtains.
- `@PRODUCT_REFERENCE`: Minimalist tall clear-glass botanical body mist bottle (`@PRODUCT_REFERENCE`) with brushed silver spray cap releasing crisp neroli mist.
- `@LOCATION_REFERENCE`: Sunlit whitewashed bedroom balcony (`@LOCATION_REFERENCE`) with sheer linen curtains swaying.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing an airy white linen shirt beside open balcony curtains)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit whitewashed bedroom balcony (`@LOCATION_REFERENCE`) with sheer linen curtains swaying)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist tall clear-glass botanical body mist bottle (`@PRODUCT_REFERENCE`) with brushed silver spray cap releasing crisp neroli mist)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Clean 50mm shot as `@PERSON_REFERENCE` raises `@PRODUCT_REFERENCE` lightly near her shoulder.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, two fine backlit mist clouds disperse gracefully through warm morning air.

## Main Production Prompt

### A. Video Objective
Convey crisp Mediterranean botanical freshness in light airy motion.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing an airy white linen shirt beside open balcony curtains applying/demonstrating Minimalist tall clear-glass botanical body mist bottle (`@PRODUCT_REFERENCE`) with brushed silver spray cap releasing crisp neroli mist.

### D. Environment, Physical Geography & Prop Continuity
Sunlit whitewashed bedroom balcony (`@LOCATION_REFERENCE`) with sheer linen curtains swaying. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at chest height, 24fps.

### F. Lighting
Bright crisp morning sunlight (5000K) backlighting fine mist droplets and sheer white linen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Clean 50mm shot as `@PERSON_REFERENCE` raises `@PRODUCT_REFERENCE` lightly near her shoulder.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, two fine backlit mist clouds disperse gracefully through warm morning air.

### H. Audio
Crisp airy atomizer spritz-spritz and gentle morning balcony breeze. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid heavy dripping wet stains on shirt, garbled bottle labels, extra hands, or distorted face.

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
