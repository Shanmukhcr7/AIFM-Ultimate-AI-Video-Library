# BS-004: The Golden Botanical Cleansing Oil Milky Emulsion

Category: Beauty and Skincare Advertisements
Subcategory: Cleansers & Double-Cleanse
Concept ID: BS-004
Target Audience: Skincare routine builders aged 18–45
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit ceramic basin (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` rubs golden botanical cleansing oil (`@PRODUCT_REFERENCE`) lightly on dry palms, adds a splash of clear water, and watches it emulsify smoothly into silky milk.

## Creative Objective

Demonstrate clean zero-residue oil-to-milk emulsification.

## Why This Concept Works

Watching golden oil transform instantly into milky rinse water reassures buyers it won't clog pores.

## Visual Hook

Clear golden botanical oil meets cool tap water on fingertips—instantly turning into a weightless milky-white rinse cloud.

## Required References

- `@PERSON_REFERENCE`: Model's hands & wrists (`@PERSON_REFERENCE`) wearing a soft waffle-cotton spa headband cuff.
- `@PRODUCT_REFERENCE`: Golden chamomile botanical cleansing oil (`@PRODUCT_REFERENCE`) transforming smoothly from clear amber oil into a silky milky-white emulsion on contact with water.
- `@LOCATION_REFERENCE`: Sunlit minimalist ceramic bathroom basin (`@LOCATION_REFERENCE`) with warm morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model's hands & wrists (`@PERSON_REFERENCE`) wearing a soft waffle-cotton spa headband cuff)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist ceramic bathroom basin (`@LOCATION_REFERENCE`) with warm morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Golden chamomile botanical cleansing oil (`@PRODUCT_REFERENCE`) transforming smoothly from clear amber oil into a silky milky-white emulsion on contact with water)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up of gleaming golden botanical oil (`@PRODUCT_REFERENCE`) glistening smoothly on `@PERSON_REFERENCE`'s dry palm.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, cool clear droplets hit the palm and emulsify smoothly into a soft milky-white lotion swirl.

## Main Production Prompt

### A. Video Objective
Demonstrate clean zero-residue oil-to-milk emulsification.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Model's hands & wrists (`@PERSON_REFERENCE`) wearing a soft waffle-cotton spa headband cuff applying/demonstrating Golden chamomile botanical cleansing oil (`@PRODUCT_REFERENCE`) transforming smoothly from clear amber oil into a silky milky-white emulsion on contact with water.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist ceramic bathroom basin (`@LOCATION_REFERENCE`) with warm morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled over the sunlit palm and basin, 24fps.

### F. Lighting
Warm crisp morning window light (4900K) illuminating golden oil turning milky white.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up of gleaming golden botanical oil (`@PRODUCT_REFERENCE`) glistening smoothly on `@PERSON_REFERENCE`'s dry palm.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, cool clear droplets hit the palm and emulsify smoothly into a soft milky-white lotion swirl.

### H. Audio
Soft delicate water droplet splash, silky palm rub, and quiet morning bathroom stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid giant soapy bubble suds, messy dirty sink, garbled bottle labels, or distorted fingers.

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
- **Duration:** 10 seconds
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
