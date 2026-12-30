# FC-027: The Belted Gabardine Trench Coat River-Bridge Stride

Category: Fashion and Clothing Advertisements
Subcategory: Classic Outerwear & Womenswear
Concept ID: FC-027
Target Audience: Classic womenswear buyers aged 24–55
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking briskly across a misty autumn stone bridge (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` knots the waist belt of a honey-stone gabardine trench coat (`@PRODUCT_REFERENCE`) casually in one fluid motion as golden leaves swirl lightly.

## Creative Objective

Showcase classic trench-coat movement, storm-flap structure, and timeless autumn silhouette.

## Why This Concept Works

Casual knotted trench belts (instead of stiff buckle fastening) look effortlessly editorial in motion.

## Visual Hook

A classic honey-stone gabardine trench coat billows gracefully behind brisk footsteps across a misty golden-leaf river bridge.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a soft charcoal knit turtleneck, tailored ankle boots, and leather crossbody.
- `@PRODUCT_REFERENCE`: Classic water-resistant honey-stone cotton-gabardine belted trench coat (`@PRODUCT_REFERENCE`) with storm flap, horn buttons, and crisp D-ring waist belt.
- `@LOCATION_REFERENCE`: Misty autumn stone river bridge (`@LOCATION_REFERENCE`) lined with golden-yellow plane trees.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a soft charcoal knit turtleneck, tailored ankle boots, and leather crossbody)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Misty autumn stone river bridge (`@LOCATION_REFERENCE`) lined with golden-yellow plane trees)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Classic water-resistant honey-stone cotton-gabardine belted trench coat (`@PRODUCT_REFERENCE`) with storm flap, horn buttons, and crisp D-ring waist belt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm gimbal tracking shot as `@PERSON_REFERENCE` walks steadily across the stone bridge with the open trench skirt billowing gently.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the gabardine waist belt smoothly into a casual half-knot and slips hands into pockets.

## Main Production Prompt

### A. Video Objective
Showcase classic trench-coat movement, storm-flap structure, and timeless autumn silhouette.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a soft charcoal knit turtleneck, tailored ankle boots, and leather crossbody wearing/styling Classic water-resistant honey-stone cotton-gabardine belted trench coat (`@PRODUCT_REFERENCE`) with storm flap, horn buttons, and crisp D-ring waist belt.

### D. Environment, Physical Geography & Prop Continuity
Misty autumn stone river bridge (`@LOCATION_REFERENCE`) lined with golden-yellow plane trees. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking shot moving gently beside and ahead, 24fps.

### F. Lighting
Soft golden overcast autumn morning light (5000K) warming honey gabardine and yellow plane leaves.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm gimbal tracking shot as `@PERSON_REFERENCE` walks steadily across the stone bridge with the open trench skirt billowing gently.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the gabardine waist belt smoothly into a casual half-knot and slips hands into pockets.

### H. Audio
Crisp dense cotton-gabardine coat swish, leather boot steps on bridge stone, and gentle river breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic raincoat look, missing belt loops, extra coat tails, or distorted hands.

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
