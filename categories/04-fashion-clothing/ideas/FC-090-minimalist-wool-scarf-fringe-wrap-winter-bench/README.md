# FC-090: The Brushed Mohair-Wool Check Scarf Winter Wrap

Category: Fashion and Clothing Advertisements
Subcategory: Winter Accessories & Cozy
Concept ID: FC-090
Target Audience: Autumn/winter accessory & gift buyers aged 18–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing beside a frosty winter park bench (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` loops an oversized brushed mohair-wool check scarf (`@PRODUCT_REFERENCE`) casually around their neck, letting the thick twisted tassels settle smoothly.

## Creative Objective

Showcase plush mohair loft and rich tonal check pattern contrast against dark coats.

## Why This Concept Works

The effortless one-loop winter scarf toss over a dark coat is a timeless seasonal bestseller hook.

## Visual Hook

Fingertips toss a lofty brushed mohair windowpane scarf effortlessly over a charcoal wool shoulder in crisp winter morning light.

## Required References

- `@PERSON_REFERENCE`: Creator (`@PERSON_REFERENCE`) wearing a clean charcoal wool coat.
- `@PRODUCT_REFERENCE`: Oversized lofty brushed mohair-and-wool windowpane-check scarf (`@PRODUCT_REFERENCE`) in warm camel, cream, and slate with thick twisted tassels.
- `@LOCATION_REFERENCE`: Crisp sunlit winter park iron bench (`@LOCATION_REFERENCE`) dusted lightly with frost.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creator (`@PERSON_REFERENCE`) wearing a clean charcoal wool coat)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp sunlit winter park iron bench (`@LOCATION_REFERENCE`) dusted lightly with frost)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Oversized lofty brushed mohair-and-wool windowpane-check scarf (`@PRODUCT_REFERENCE`) in warm camel, cream, and slate with thick twisted tassels)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium 50mm shot as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` around their neck against crisp charcoal wool.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tosses one end smoothly over the opposite shoulder as thick twisted tassels settle softly.

## Main Production Prompt

### A. Video Objective
Showcase plush mohair loft and rich tonal check pattern contrast against dark coats.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Creator (`@PERSON_REFERENCE`) wearing a clean charcoal wool coat wearing/styling Oversized lofty brushed mohair-and-wool windowpane-check scarf (`@PRODUCT_REFERENCE`) in warm camel, cream, and slate with thick twisted tassels.

### D. Environment, Physical Geography & Prop Continuity
Crisp sunlit winter park iron bench (`@LOCATION_REFERENCE`) dusted lightly with frost. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at chest-to-face height, 24fps.

### F. Lighting
Crisp low winter morning sunlight (4900K) backlighting fuzzy brushed mohair fibers.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium 50mm shot as `@PERSON_REFERENCE` lifts `@PRODUCT_REFERENCE` around their neck against crisp charcoal wool.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tosses one end smoothly over the opposite shoulder as thick twisted tassels settle softly.

### H. Audio
Soft plush mohair wool brush and crisp quiet winter park morning air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat printed polyester scarf, tangled extra tassels, garbled sewn-on patch text, or distorted fingers.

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
