# FC-084: The Indigo Selvedge Canvas Maker's Apron Cross-Back

Category: Fashion and Clothing Advertisements
Subcategory: Workwear & Studio Uniforms
Concept ID: FC-084
Target Audience: Chefs, ceramicists, baristas, and craft makers aged 20–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing inside a sunlit pottery studio (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` settles the leather cross-back straps of an indigo selvedge maker's apron (`@PRODUCT_REFERENCE`) and ties the cotton webbing waist straps neatly in front.

## Creative Objective

Show ergonomic zero-neck-strain cross-back apron craft for serious makers.

## Why This Concept Works

Cross-back leather & brass grommet aprons are hugely popular among baristas, chefs, and studio artists.

## Visual Hook

Fingertips cinch heavy indigo cross-back straps through solid brass grommets and tie a crisp waist knot ready for studio work.

## Required References

- `@PERSON_REFERENCE`: Ceramicist (`@PERSON_REFERENCE`) wearing a clean rolled-sleeve ecru tee.
- `@PRODUCT_REFERENCE`: Heavyweight 12oz indigo selvedge denim & vegetable-tanned leather cross-back maker's apron (`@PRODUCT_REFERENCE`) with solid brass grommets.
- `@LOCATION_REFERENCE`: Sunlit artisan pottery studio (`@LOCATION_REFERENCE`) with wooden shelving of raw clay vessels behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Ceramicist (`@PERSON_REFERENCE`) wearing a clean rolled-sleeve ecru tee)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit artisan pottery studio (`@LOCATION_REFERENCE`) with wooden shelving of raw clay vessels behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavyweight 12oz indigo selvedge denim & vegetable-tanned leather cross-back maker's apron (`@PRODUCT_REFERENCE`) with solid brass grommets)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` adjusts the vegetable-tanned leather shoulder straps of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the waist straps forward and ties a crisp secure knot across the front bib.

## Main Production Prompt

### A. Video Objective
Show ergonomic zero-neck-strain cross-back apron craft for serious makers.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Ceramicist (`@PERSON_REFERENCE`) wearing a clean rolled-sleeve ecru tee wearing/styling Heavyweight 12oz indigo selvedge denim & vegetable-tanned leather cross-back maker's apron (`@PRODUCT_REFERENCE`) with solid brass grommets.

### D. Environment, Physical Geography & Prop Continuity
Sunlit artisan pottery studio (`@LOCATION_REFERENCE`) with wooden shelving of raw clay vessels behind. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at torso height, 24fps.

### F. Lighting
Warm morning studio window light (4800K) grazing indigo denim, brass grommets, and raw clay vessels.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm shot as `@PERSON_REFERENCE` adjusts the vegetable-tanned leather shoulder straps of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pulls the waist straps forward and ties a crisp secure knot across the front bib.

### H. Audio
Crisp stiff raw-denim fold sound, subtle brass grommet clink, and quiet sunlit pottery studio tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thin flimsy restaurant apron, garbled chest logos, extra straps, or distorted fingers.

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
