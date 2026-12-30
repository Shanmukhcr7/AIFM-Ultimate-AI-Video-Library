# FC-089: The High-Rise Pleated Oatmeal Linen Shorts Stroll

Category: Fashion and Clothing Advertisements
Subcategory: Summer Resortwear
Concept ID: FC-089
Target Audience: Warm-weather resort & minimalist buyers aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Strolling calmly through a sunlit Riviera cobblestone alley (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wears tailored double-pleated oatmeal linen Bermudas (`@PRODUCT_REFERENCE`) with a tucked white poplin shirt, pausing lightly in warm breeze.

## Creative Objective

Show polished tailored shorts proportions suitable for city lunches and resort evenings.

## Why This Concept Works

Tailored pleated linen Bermudas bridge casual comfort and crisp blazer-ready polish.

## Visual Hook

Tailored summer ease—double-pleated oatmeal Belgian linen Bermudas paired with crisp white poplin in sunlit coastal alleys.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a crisp tucked white poplin shirt with rolled sleeves and leather slides.
- `@PRODUCT_REFERENCE`: Tailored high-rise double-pleated oatmeal Belgian-linen Bermudas (`@PRODUCT_REFERENCE`) with horn waist button and clean cuffed hems.
- `@LOCATION_REFERENCE`: Sunlit terracotta cobblestone Riviera alleyway (`@LOCATION_REFERENCE`) lined with bougainvillea.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a crisp tucked white poplin shirt with rolled sleeves and leather slides)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit terracotta cobblestone Riviera alleyway (`@LOCATION_REFERENCE`) lined with bougainvillea)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tailored high-rise double-pleated oatmeal Belgian-linen Bermudas (`@PRODUCT_REFERENCE`) with horn waist button and clean cuffed hems)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` strolls calmly past sunlit terracotta walls wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides one hand comfortably into the angled side pocket, highlighting crisp front pleats.

## Main Production Prompt

### A. Video Objective
Show polished tailored shorts proportions suitable for city lunches and resort evenings.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a crisp tucked white poplin shirt with rolled sleeves and leather slides wearing/styling Tailored high-rise double-pleated oatmeal Belgian-linen Bermudas (`@PRODUCT_REFERENCE`) with horn waist button and clean cuffed hems.

### D. Environment, Physical Geography & Prop Continuity
Sunlit terracotta cobblestone Riviera alleyway (`@LOCATION_REFERENCE`) lined with bougainvillea. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking smoothly at waist-to-knee height, 24fps.

### F. Lighting
Warm afternoon Mediterranean sunlight (4700K) grazing oatmeal linen pleats and warm stone.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` strolls calmly past sunlit terracotta walls wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` slides one hand comfortably into the angled side pocket, highlighting crisp front pleats.

### H. Audio
Soft airy Belgian linen rustle, gentle leather slide footsteps on stone, and warm summer breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid short frayed denim cutoffs, wrinkled crumpled fabric, extra pockets, or distorted hands.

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
