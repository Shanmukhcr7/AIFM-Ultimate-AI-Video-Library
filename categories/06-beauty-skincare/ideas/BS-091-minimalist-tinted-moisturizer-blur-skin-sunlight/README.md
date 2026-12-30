# BS-091: The Satin Serum Skin-Tint Natural Daylight Finish

Category: Beauty and Skincare Advertisements
Subcategory: Complexion & Skin Tints
Concept ID: BS-091
Target Audience: Minimalist makeup buyers aged 20–52
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in honest morning window light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` taps the final seamless blend of squalane skin-tint serum (`@PRODUCT_REFERENCE`) across her cheek and turns toward daylight showing healthy, real pore texture.

## Creative Objective

Build radical trust by celebrating realistic pore texture with subtle redness evening.

## Why This Concept Works

Unfiltered daylight skin checks outperform airbrushed beauty ads in buyer trust.

## Visual Hook

Real skin pores, zero heavy filter—just breathable squalane skin-tint evening redness naturally in honest morning window light.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with natural skin pores turning gently in crisp daylight.
- `@PRODUCT_REFERENCE`: Breathable satin-finish squalane skin-tint serum (`@PRODUCT_REFERENCE`) blended seamlessly across cheek and nose leaving realistic luminous skin texture.
- `@LOCATION_REFERENCE`: Sunlit Parisian apartment window (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with natural skin pores turning gently in crisp daylight)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Parisian apartment window (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Breathable satin-finish squalane skin-tint serum (`@PRODUCT_REFERENCE`) blended seamlessly across cheek and nose leaving realistic luminous skin texture)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` finishes tapping `@PRODUCT_REFERENCE` smoothly across her mid-cheek.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns calmly into direct morning light, showing even tone with visible healthy skin texture.

## Main Production Prompt

### A. Video Objective
Build radical trust by celebrating realistic pore texture with subtle redness evening.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with natural skin pores turning gently in crisp daylight applying/demonstrating Breathable satin-finish squalane skin-tint serum (`@PRODUCT_REFERENCE`) blended seamlessly across cheek and nose leaving realistic luminous skin texture.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Parisian apartment window (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm portrait prime at face height, 24fps, razor-sharp natural skin focus.

### F. Lighting
Honest crisp morning window light (5100K) preserving real skin texture and soft satin finish.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` finishes tapping `@PRODUCT_REFERENCE` smoothly across her mid-cheek.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns calmly into direct morning light, showing even tone with visible healthy skin texture.

### H. Audio
Soft gentle fingertip tap and quiet morning apartment stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid plastic waxy airbrushed skin, heavy cakey mask foundation, extra fingers, or studio ring-light glare.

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
