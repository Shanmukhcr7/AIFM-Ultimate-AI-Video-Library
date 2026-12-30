# FC-017: The Hand-Block Indigo Cotton Kurta Veranda Breeze

Category: Fashion and Clothing Advertisements
Subcategory: South Asian Menswear & Craft
Concept ID: FC-017
Target Audience: Resort & festive menswear buyers aged 22–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly along a sunlit sandstone veranda (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` adjusts the mandarin collar of an indigo hand-block cotton kurta (`@PRODUCT_REFERENCE`) as warm morning breeze catches its airy side vents.

## Creative Objective

Celebrate breathable artisanal block-print heritage in effortless modern resort framing.

## Why This Concept Works

Featherlight cotton catching morning veranda air communicates comfort and craft simultaneously.

## Visual Hook

Breezy morning veranda sunlight catches crisp hand-block indigo motifs on featherlight cotton mulmul.

## Required References

- `@PERSON_REFERENCE`: Man (`@PERSON_REFERENCE`) wearing tailored ivory linen-cotton drawstring trousers and leather kolhapuri sandals.
- `@PRODUCT_REFERENCE`: Breathable hand-block-printed indigo & cream mulmul cotton straight kurta (`@PRODUCT_REFERENCE`) with clean mandarin collar and subtle wooden buttons.
- `@LOCATION_REFERENCE`: Sunlit terracotta-pink sandstone veranda (`@LOCATION_REFERENCE`) with potted bougainvillea and carved stone pillars.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Man (`@PERSON_REFERENCE`) wearing tailored ivory linen-cotton drawstring trousers and leather kolhapuri sandals)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit terracotta-pink sandstone veranda (`@LOCATION_REFERENCE`) with potted bougainvillea and carved stone pillars)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Breathable hand-block-printed indigo & cream mulmul cotton straight kurta (`@PRODUCT_REFERENCE`) with clean mandarin collar and subtle wooden buttons)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium 50mm tracking shot as `@PERSON_REFERENCE` strolls calmly beside carved veranda pillars wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses beside sunlit bougainvillea, fastening the top wooden collar button gently.

## Main Production Prompt

### A. Video Objective
Celebrate breathable artisanal block-print heritage in effortless modern resort framing.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Man (`@PERSON_REFERENCE`) wearing tailored ivory linen-cotton drawstring trousers and leather kolhapuri sandals wearing/styling Breathable hand-block-printed indigo & cream mulmul cotton straight kurta (`@PRODUCT_REFERENCE`) with clean mandarin collar and subtle wooden buttons.

### D. Environment, Physical Geography & Prop Continuity
Sunlit terracotta-pink sandstone veranda (`@LOCATION_REFERENCE`) with potted bougainvillea and carved stone pillars. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking shot moving gently beside the veranda pillars, 24fps.

### F. Lighting
Warm crisp morning courtyard sunlight (4700K) grazing indigo cotton print and pink sandstone.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium 50mm tracking shot as `@PERSON_REFERENCE` strolls calmly beside carved veranda pillars wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses beside sunlit bougainvillea, fastening the top wooden collar button gently.

### H. Audio
Soft airy cotton mulmul flutter in morning breeze, gentle leather sandal steps on stone, and cheerful birdsong. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid smudged chaotic print distortion, stiff shiny satin fabric, extra arms, or garbled stone carvings.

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
