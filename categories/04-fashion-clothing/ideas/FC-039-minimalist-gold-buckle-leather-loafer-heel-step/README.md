# FC-039: The Sculpted Ivory Leather Slingback Heel Gallery Step

Category: Fashion and Clothing Advertisements
Subcategory: Womenswear Footwear
Concept ID: FC-039
Target Audience: Working women and evening footwear buyers aged 24–50
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly through a sunlit travertine gallery corridor (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steps gracefully across geometric window shadows wearing sculpted ivory calfskin slingback heels (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase walkable kitten-heel balance and architectural calfskin craft.

## Why This Concept Works

Fluid trouser hems parting cleanly over pointed-toe slingbacks in sunlit stone corridors feels unmistakably editorial.

## Visual Hook

Low ankle-level tracking shot—fluid cream silk trousers part cleanly over sculpted ivory calfskin slingbacks and brushed-gold heels.

## Required References

- `@PERSON_REFERENCE`: Woman's lower legs (`@PERSON_REFERENCE`) wearing fluid wide-leg cream silk trousers.
- `@PRODUCT_REFERENCE`: Architectural ivory calfskin pointed-toe slingback kitten heels (`@PRODUCT_REFERENCE`) with sculptural brushed-gold curved heel accent.
- `@LOCATION_REFERENCE`: Sunlit pale travertine architectural gallery corridor (`@LOCATION_REFERENCE`) with clean geometric window shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman's lower legs (`@PERSON_REFERENCE`) wearing fluid wide-leg cream silk trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit pale travertine architectural gallery corridor (`@LOCATION_REFERENCE`) with clean geometric window shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Architectural ivory calfskin pointed-toe slingback kitten heels (`@PRODUCT_REFERENCE`) with sculptural brushed-gold curved heel accent)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm side-tracking shot capturing `@PRODUCT_REFERENCE` stepping cleanly across geometric travertine shadows beneath fluid cream trousers.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer pauses gracefully on a sunlit square, pivoting slightly to catch the brushed-gold heel accent.

## Main Production Prompt

### A. Video Objective
Showcase walkable kitten-heel balance and architectural calfskin craft.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman's lower legs (`@PERSON_REFERENCE`) wearing fluid wide-leg cream silk trousers wearing/styling Architectural ivory calfskin pointed-toe slingback kitten heels (`@PRODUCT_REFERENCE`) with sculptural brushed-gold curved heel accent.

### D. Environment, Physical Geography & Prop Continuity
Sunlit pale travertine architectural gallery corridor (`@LOCATION_REFERENCE`) with clean geometric window shadows. Fixed spatial positions throughout.

### E. Cinematography
50mm low floor-level gimbal tracking smoothly alongside the stride, 24fps.

### F. Lighting
Crisp morning gallery window sunlight (5000K) casting geometric shadows across travertine.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm side-tracking shot capturing `@PRODUCT_REFERENCE` stepping cleanly across geometric travertine shadows beneath fluid cream trousers.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer pauses gracefully on a sunlit square, pivoting slightly to catch the brushed-gold heel accent.

### H. Audio
Crisp subtle heel tap on travertine stone, soft silk trouser hem whisper, and serene gallery room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wobbling broken stiletto heel, extra feet, shiny plastic shoes, or distorted ankles.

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
