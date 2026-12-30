# BS-094: The Whipped Shea & Vanilla Body Butter Melt

Category: Beauty and Skincare Advertisements
Subcategory: Winter Bodycare & Hydration
Concept ID: BS-094
Target Audience: Dry-skin winter bodycare buyers aged 20–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

In warm winter morning light (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` smooths a rich scoop of cloud-whipped shea-and-vanilla body butter (`@PRODUCT_REFERENCE`) gently across her forearm into velvety satin hydration.

## Creative Objective

Showcase lush whipped butter richness that melts cleanly on body heat.

## Why This Concept Works

Whipped butter melting effortlessly into winter skin satisfies visual texture cravings.

## Visual Hook

Thick cloud-whipped shea butter melts instantly on contact with warm skin—leaving soft satin barrier comfort without heavy wax.

## Required References

- `@PERSON_REFERENCE`: Woman's hand & forearm (`@PERSON_REFERENCE`) wearing a cozy cream knit sweater pushed to elbow.
- `@PRODUCT_REFERENCE`: Thick cloud-whipped unrefined shea & Madagascar vanilla body butter (`@PRODUCT_REFERENCE`) melting richly onto dry winter skin.
- `@LOCATION_REFERENCE`: Warm sunlit bedroom window bench (`@LOCATION_REFERENCE`) in soft winter morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman's hand & forearm (`@PERSON_REFERENCE`) wearing a cozy cream knit sweater pushed to elbow)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit bedroom window bench (`@LOCATION_REFERENCE`) in soft winter morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Thick cloud-whipped unrefined shea & Madagascar vanilla body butter (`@PRODUCT_REFERENCE`) melting richly onto dry winter skin)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up showing a thick cloud-whipped ivory dollop of `@PRODUCT_REFERENCE` on `@PERSON_REFERENCE`'s forearm.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides her palm smoothly along her forearm, melting `@PRODUCT_REFERENCE` into luminous satin softness.

## Main Production Prompt

### A. Video Objective
Showcase lush whipped butter richness that melts cleanly on body heat.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Woman's hand & forearm (`@PERSON_REFERENCE`) wearing a cozy cream knit sweater pushed to elbow applying/demonstrating Thick cloud-whipped unrefined shea & Madagascar vanilla body butter (`@PRODUCT_REFERENCE`) melting richly onto dry winter skin.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit bedroom window bench (`@LOCATION_REFERENCE`) in soft winter morning light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime tracking the forearm glide, 24fps.

### F. Lighting
Warm 4500K winter morning window sunbeams grazing soft whipped texture and hydrated skin.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up showing a thick cloud-whipped ivory dollop of `@PRODUCT_REFERENCE` on `@PERSON_REFERENCE`'s forearm.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` glides her palm smoothly along her forearm, melting `@PRODUCT_REFERENCE` into luminous satin softness.

### H. Audio
Soft rich cream glide on skin and serene quiet winter morning stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid watery runny lotion, chalky white streaks, garbled jar text, or distorted fingers.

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
