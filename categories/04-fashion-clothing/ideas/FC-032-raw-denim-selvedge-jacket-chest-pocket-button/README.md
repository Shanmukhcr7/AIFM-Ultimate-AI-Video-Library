# FC-032: The Type-II Selvedge Denim Trucker Jacket Cuff Snap

Category: Fashion and Clothing Advertisements
Subcategory: Heritage Denim & Workwear
Concept ID: FC-032
Target Audience: Denim collectors and heritage streetwear buyers aged 18–48
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in a sunlit industrial brick alley (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` fastens the oxidized iron cuff button of a Type-II indigo selvedge trucker jacket (`@PRODUCT_REFERENCE`) and settles his collar cleanly.

## Creative Objective

Showcase authentic Type-II twin-pleat geometry and crisp raw denim fade potential.

## Why This Concept Works

Denim collectors recognize Type-II front pleats immediately; tactile cuff buttoning seals the silhouette.

## Visual Hook

Macro close-up of twin front knife-pleats and oxidized iron buttons on a crisp 13.5oz Japanese selvedge trucker jacket.

## Required References

- `@PERSON_REFERENCE`: Creator (`@PERSON_REFERENCE`) wearing a clean heavyweight white tee underneath.
- `@PRODUCT_REFERENCE`: Boxy indigo Type-II 13.5oz Japanese selvedge denim trucker jacket (`@PRODUCT_REFERENCE`) with twin pleated front chest pockets and oxidized iron donut buttons.
- `@LOCATION_REFERENCE`: Sunlit industrial brick alley (`@LOCATION_REFERENCE`) with warm afternoon concrete texture.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator (`@PERSON_REFERENCE`) wearing a clean heavyweight white tee underneath)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit industrial brick alley (`@LOCATION_REFERENCE`) with warm afternoon concrete texture)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Boxy indigo Type-II 13.5oz Japanese selvedge denim trucker jacket (`@PRODUCT_REFERENCE`) with twin pleated front chest pockets and oxidized iron donut buttons)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up framing the twin front knife-pleats and oxidized iron buttons of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` fastens the left cuff button cleanly and adjusts the boxy cropped hem.

## Main Production Prompt

### A. Video Objective
Showcase authentic Type-II twin-pleat geometry and crisp raw denim fade potential.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Creator (`@PERSON_REFERENCE`) wearing a clean heavyweight white tee underneath wearing/styling Boxy indigo Type-II 13.5oz Japanese selvedge denim trucker jacket (`@PRODUCT_REFERENCE`) with twin pleated front chest pockets and oxidized iron donut buttons.

### D. Environment, Physical Geography & Prop Continuity
Sunlit industrial brick alley (`@LOCATION_REFERENCE`) with warm afternoon concrete texture. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at chest-to-cuff height, 24fps, slight smooth arc.

### F. Lighting
Warm late-afternoon brick-alley sunlight (4500K) grazing crisp indigo twill and copper contrast stitching.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up framing the twin front knife-pleats and oxidized iron buttons of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` fastens the left cuff button cleanly and adjusts the boxy cropped hem.

### H. Audio
Crisp stiff raw-denim sleeve creak, subtle iron button clink, and quiet afternoon alley air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid pre-ripped fake acid-wash fades, extra chest pockets, garbled leather tabs, or distorted hands.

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
