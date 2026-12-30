# FC-041: The Chestnut Merino-Shearling Flight Jacket Winter

Category: Fashion and Clothing Advertisements
Subcategory: Winter Luxury Outerwear
Concept ID: FC-041
Target Audience: Heritage outerwear & luxury winter buyers aged 26–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing on a snow-dusted stone bridge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` turns up the plush cream shearling collar of a chestnut aviator jacket (`@PRODUCT_REFERENCE`) and buckles the twin leather throat strap snugly.

## Creative Objective

Showcase heirloom shearling density and rugged winter warmth.

## Why This Concept Works

Cream curled shearling contrasting against chestnut Nappa leather in crisp snow light is pure winter luxury.

## Visual Hook

Fingertips buckle twin leather throat straps across a plush cream merino-shearling collar in crisp winter morning sun.

## Required References

- `@PERSON_REFERENCE`: Traveler (`@PERSON_REFERENCE`) wearing a clean charcoal cashmere knit sweater underneath.
- `@PRODUCT_REFERENCE`: Heirloom chestnut Nappa-finish lambskin aviator jacket (`@PRODUCT_REFERENCE`) with thick cream curled merino-shearling collar and twin leather buckle throat straps.
- `@LOCATION_REFERENCE`: Crisp snow-dusted stone mountain bridge at golden winter morning (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Traveler (`@PERSON_REFERENCE`) wearing a clean charcoal cashmere knit sweater underneath)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp snow-dusted stone mountain bridge at golden winter morning (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heirloom chestnut Nappa-finish lambskin aviator jacket (`@PRODUCT_REFERENCE`) with thick cream curled merino-shearling collar and twin leather buckle throat straps)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` lifts the thick cream shearling collar of `@PRODUCT_REFERENCE` around their neck.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` threads the leather throat strap cleanly through the brass buckle and tucks the collar snug.

## Main Production Prompt

### A. Video Objective
Showcase heirloom shearling density and rugged winter warmth.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Traveler (`@PERSON_REFERENCE`) wearing a clean charcoal cashmere knit sweater underneath wearing/styling Heirloom chestnut Nappa-finish lambskin aviator jacket (`@PRODUCT_REFERENCE`) with thick cream curled merino-shearling collar and twin leather buckle throat straps.

### D. Environment, Physical Geography & Prop Continuity
Crisp snow-dusted stone mountain bridge at golden winter morning (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at collar height, 24fps, crisp shearling curl focus.

### F. Lighting
Crisp low golden winter morning sunlight (4400K) illuminating cream shearling curls.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` lifts the thick cream shearling collar of `@PRODUCT_REFERENCE` around their neck.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` threads the leather throat strap cleanly through the brass buckle and tucks the collar snug.

### H. Audio
Crisp supple Nappa leather creak, subtle brass buckle clink, and quiet crisp winter mountain air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cheap plastic sherpa fleece, peeling faux leather, extra buckles, or distorted fingers.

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
