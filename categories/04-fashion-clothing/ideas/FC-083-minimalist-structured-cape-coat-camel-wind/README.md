# FC-083: The Sculptural Camel Wool Cape Coat Evening Sweep

Category: Fashion and Clothing Advertisements
Subcategory: Editorial Outerwear & Womenswear
Concept ID: FC-083
Target Audience: Luxury womenswear & editorial shoppers aged 26–58
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking with poised elegance beneath a warm-lit stone colonnade (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lets the circular hem of a double-faced camel wool cape coat (`@PRODUCT_REFERENCE`) sweep fluidly through twilight air.

## Creative Objective

Showcase dramatic architectural cape volume and refined glove-sleeve pairing.

## Why This Concept Works

Camel wool cape movement paired with sleek black leather gloves delivers pure timeless cinema.

## Visual Hook

Architectural camel wool billows like sculpted wings as black-gloved hands slip gracefully through concealed cape arm-slits.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing sleek black leather elbow-length gloves and dark slim trousers.
- `@PRODUCT_REFERENCE`: Architectural double-faced camel virgin-wool cape coat (`@PRODUCT_REFERENCE`) with sculpted arm slits and sweeping circular drape.
- `@LOCATION_REFERENCE`: Quiet twilight European stone museum colonnade (`@LOCATION_REFERENCE`) lit by warm architectural uplights.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing sleek black leather elbow-length gloves and dark slim trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet twilight European stone museum colonnade (`@LOCATION_REFERENCE`) lit by warm architectural uplights)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural double-faced camel virgin-wool cape coat (`@PRODUCT_REFERENCE`) with sculpted arm slits and sweeping circular drape)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm arc as `@PERSON_REFERENCE` walks steadily past illuminated stone columns with `@PRODUCT_REFERENCE` sweeping gracefully behind.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently at the colonnade steps and adjusts the warm camel collar with black-gloved fingers.

## Main Production Prompt

### A. Video Objective
Showcase dramatic architectural cape volume and refined glove-sleeve pairing.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing sleek black leather elbow-length gloves and dark slim trousers wearing/styling Architectural double-faced camel virgin-wool cape coat (`@PRODUCT_REFERENCE`) with sculpted arm slits and sweeping circular drape.

### D. Environment, Physical Geography & Prop Continuity
Quiet twilight European stone museum colonnade (`@LOCATION_REFERENCE`) lit by warm architectural uplights. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal arc moving smoothly beside and behind the stride, 24fps.

### F. Lighting
Warm 3300K stone colonnade uplights contrasting cleanly against cool twilight sky.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm arc as `@PERSON_REFERENCE` walks steadily past illuminated stone columns with `@PRODUCT_REFERENCE` sweeping gracefully behind.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently at the colonnade steps and adjusts the warm camel collar with black-gloved fingers.

### H. Audio
Soft sweeping double-faced wool cape swoosh, crisp heeled steps on stone, and serene twilight city tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid sloppy shapeless poncho, shiny polyester fabric, extra arms, or distorted gloves.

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
- **Duration:** 15 seconds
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
