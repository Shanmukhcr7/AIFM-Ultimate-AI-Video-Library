# FC-040: The Terracotta Belted Linen Jumpsuit Courtyard Walk

Category: Fashion and Clothing Advertisements
Subcategory: Summer Womenswear & Jumpsuits
Concept ID: FC-040
Target Audience: Resort & sustainable fashion shoppers aged 24–48
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Strolling through a sunlit olive-tree courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` adjusts the wide self-tie belt of a burnt-terracotta linen jumpsuit (`@PRODUCT_REFERENCE`) and slips hands comfortably into its deep patch pockets.

## Creative Objective

Show structured one-piece summer versatility and rich natural flax color.

## Why This Concept Works

Burnt terracotta against silver-green olive leaves delivers immediate natural color harmony.

## Visual Hook

Burnt-terracotta flax linen glows warmly beneath silver-green olive trees in crisp Mediterranean afternoon light.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing minimal leather sandals and relaxed natural waves.
- `@PRODUCT_REFERENCE`: Tailored burnt-terracotta heavyweight European-flax utility jumpsuit (`@PRODUCT_REFERENCE`) with horn-button front placket and wide self-tie waist belt.
- `@LOCATION_REFERENCE`: Sunlit olive-tree terracotta garden courtyard (`@LOCATION_REFERENCE`) with warm stone path.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing minimal leather sandals and relaxed natural waves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit olive-tree terracotta garden courtyard (`@LOCATION_REFERENCE`) with warm stone path)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Tailored burnt-terracotta heavyweight European-flax utility jumpsuit (`@PRODUCT_REFERENCE`) with horn-button front placket and wide self-tie waist belt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks calmly along the stone garden path wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses beside an olive trunk, tightening the wide linen waist belt cleanly.

## Main Production Prompt

### A. Video Objective
Show structured one-piece summer versatility and rich natural flax color.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing minimal leather sandals and relaxed natural waves wearing/styling Tailored burnt-terracotta heavyweight European-flax utility jumpsuit (`@PRODUCT_REFERENCE`) with horn-button front placket and wide self-tie waist belt.

### D. Environment, Physical Geography & Prop Continuity
Sunlit olive-tree terracotta garden courtyard (`@LOCATION_REFERENCE`) with warm stone path. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal backward tracking shot at mid-body height, 24fps.

### F. Lighting
Warm 4500K Mediterranean afternoon sunlight filtering through olive leaves.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks calmly along the stone garden path wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses beside an olive trunk, tightening the wide linen waist belt cleanly.

### H. Audio
Soft crisp flax linen rustle, gentle leather sandal footsteps on warm stone, and quiet afternoon cicada breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny synthetic jumpsuit fabric, extra pockets, crooked belt tie, or distorted hands.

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
