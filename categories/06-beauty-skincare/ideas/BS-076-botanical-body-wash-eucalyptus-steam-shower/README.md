# BS-076: The Eucalyptus & Hinoki Body Wash Shower Steam

Category: Beauty and Skincare Advertisements
Subcategory: Luxury Shower & Bodycare
Concept ID: BS-076
Target Audience: Morning-routine & spa-shower buyers aged 22–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit travertine rain shower (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` presses the matte-black pump of a smoked-green eucalyptus shower gel (`@PRODUCT_REFERENCE`), releasing clear herbal gel into warm morning steam.

## Creative Objective

Sell invigorating spa-shower aromatherapy and architectural bottle design.

## Why This Concept Works

Fresh eucalyptus + smoked-green glass in sunlit shower steam is an instant wellness visual.

## Visual Hook

Warm shower mist curls around fresh hanging eucalyptus and smoked-green glass—bringing five-star spa steam home.

## Required References

- `@PERSON_REFERENCE`: Hand & shoulder (`@PERSON_REFERENCE`) in soft warm shower mist.
- `@PRODUCT_REFERENCE`: Minimalist smoked-green glass pump bottle of eucalyptus & hinoki botanical shower gel (`@PRODUCT_REFERENCE`) perched beside fresh eucalyptus stems on travertine.
- `@LOCATION_REFERENCE`: Sunlit minimalist travertine rain shower (`@LOCATION_REFERENCE`) filled with delicate morning steam.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand & shoulder (`@PERSON_REFERENCE`) in soft warm shower mist)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist travertine rain shower (`@LOCATION_REFERENCE`) filled with delicate morning steam)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Minimalist smoked-green glass pump bottle of eucalyptus & hinoki botanical shower gel (`@PRODUCT_REFERENCE`) perched beside fresh eucalyptus stems on travertine)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up of `@PRODUCT_REFERENCE` standing beside fresh misty eucalyptus stems on travertine.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses the matte-black pump cleanly, catching clear gel in warm sunlit droplets.

## Main Production Prompt

### A. Video Objective
Sell invigorating spa-shower aromatherapy and architectural bottle design.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand & shoulder (`@PERSON_REFERENCE`) in soft warm shower mist applying/demonstrating Minimalist smoked-green glass pump bottle of eucalyptus & hinoki botanical shower gel (`@PRODUCT_REFERENCE`) perched beside fresh eucalyptus stems on travertine.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist travertine rain shower (`@LOCATION_REFERENCE`) filled with delicate morning steam. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at shower-ledge height, 24fps.

### F. Lighting
Warm crisp morning shower window light (4800K) illuminating rising steam and smoked-green glass.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up of `@PRODUCT_REFERENCE` standing beside fresh misty eucalyptus stems on travertine.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` presses the matte-black pump cleanly, catching clear gel in warm sunlit droplets.

### H. Audio
Soothing steady rain-shower spray, crisp pump click, and peaceful spa stillness. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap neon plastic body-wash bottle, overflowing suds monster, garbled bottle labels, or distorted fingers.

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
