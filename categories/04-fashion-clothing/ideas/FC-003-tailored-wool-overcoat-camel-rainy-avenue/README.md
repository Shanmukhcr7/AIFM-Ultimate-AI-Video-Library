# FC-003: The Double-Faced Camel Wool Overcoat Collar Pop

Category: Fashion and Clothing Advertisements
Subcategory: Outerwear & Tailoring
Concept ID: FC-003
Target Audience: Urban professionals and winter menswear/womenswear buyers aged 25–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Striding through a crisp stone-archway boulevard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` flips up the structured lapels of a double-faced camel wool overcoat (`@PRODUCT_REFERENCE`) and slides hands smoothly into welt pockets.

## Creative Objective

Show structured tailoring drape and effortless cold-weather elegance.

## Why This Concept Works

The collar-pop + pocket-slide motion is timeless outerwear shorthand for warmth and confidence.

## Visual Hook

Fingertips pop a structured camel-wool lapel collar cleanly upright against brisk autumn morning breeze.

## Required References

- `@PERSON_REFERENCE`: Stylishly dressed professional (`@PERSON_REFERENCE`) wearing a crisp charcoal turtleneck under tailored outerwear.
- `@PRODUCT_REFERENCE`: Structured double-faced camel hair & virgin wool longline overcoat (`@PRODUCT_REFERENCE`) with hand-finished pick-stitched lapels and horn buttons.
- `@LOCATION_REFERENCE`: Crisp autumn morning stone-archway city boulevard (`@LOCATION_REFERENCE`) with golden fallen leaves on damp pavement.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Stylishly dressed professional (`@PERSON_REFERENCE`) wearing a crisp charcoal turtleneck under tailored outerwear)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Crisp autumn morning stone-archway city boulevard (`@LOCATION_REFERENCE`) with golden fallen leaves on damp pavement)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Structured double-faced camel hair & virgin wool longline overcoat (`@PRODUCT_REFERENCE`) with hand-finished pick-stitched lapels and horn buttons)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Medium 50mm gimbal tracking shot as `@PERSON_REFERENCE` walks calmly forward and lifts the camel lapels of `@PRODUCT_REFERENCE` around their neck.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths the front drape and slips both hands cleanly into the angled welt pockets.

## Main Production Prompt

### A. Video Objective
Show structured tailoring drape and effortless cold-weather elegance.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Stylishly dressed professional (`@PERSON_REFERENCE`) wearing a crisp charcoal turtleneck under tailored outerwear wearing/styling Structured double-faced camel hair & virgin wool longline overcoat (`@PRODUCT_REFERENCE`) with hand-finished pick-stitched lapels and horn buttons.

### D. Environment, Physical Geography & Prop Continuity
Crisp autumn morning stone-archway city boulevard (`@LOCATION_REFERENCE`) with golden fallen leaves on damp pavement. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal backward walking tracking medium shot, 24fps.

### F. Lighting
Crisp golden morning autumn sunlight (4700K) grazing brushed camel wool nap.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Medium 50mm gimbal tracking shot as `@PERSON_REFERENCE` walks calmly forward and lifts the camel lapels of `@PRODUCT_REFERENCE` around their neck.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` smooths the front drape and slips both hands cleanly into the angled welt pockets.

### H. Audio
Soft brushed wool collar rustle, crisp leather-sole footsteps on damp stone, and brisk autumn breeze. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny polyester coat sheen, shifting button count, extra coat flaps, or distorted hands.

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
