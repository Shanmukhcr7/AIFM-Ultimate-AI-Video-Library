# FC-004: The Handloom Ivory & Zari Silk Saree Courtyard Drape

Category: Fashion and Clothing Advertisements
Subcategory: South Asian Couture & Handloom
Concept ID: FC-004
Target Audience: Festive couture buyers and handloom connoisseurs aged 22–55
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 15 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly across a sunlit heritage sandstone courtyard (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` lets the intricate antique-gold zari pallu of an ivory Katan silk saree (`@PRODUCT_REFERENCE`) catch morning breeze as she turns smoothly toward the carved colonnade.

## Creative Objective

Celebrate authentic Indian handloom textile luster and fluid saree movement.

## Why This Concept Works

Golden morning light skimming real zari weave inside sandstone architecture elevates handloom heritage globally.

## Visual Hook

Morning sunlight catches intricate antique-gold zari threads as an ivory handloom silk pallu floats gracefully across carved sandstone arches.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing minimal gold jhumka earrings and classic low floral bun.
- `@PRODUCT_REFERENCE`: Handwoven ivory Katan silk saree (`@PRODUCT_REFERENCE`) with authentic fine antique-gold zari border and delicate woven pallu motifs.
- `@LOCATION_REFERENCE`: Sunlit heritage sandstone haveli courtyard (`@LOCATION_REFERENCE`) with carved arches and warm morning shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing minimal gold jhumka earrings and classic low floral bun)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit heritage sandstone haveli courtyard (`@LOCATION_REFERENCE`) with carved arches and warm morning shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Handwoven ivory Katan silk saree (`@PRODUCT_REFERENCE`) with authentic fine antique-gold zari border and delicate woven pallu motifs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Tight 50mm tracking shot grazing the intricate antique-gold zari border of `@PRODUCT_REFERENCE` trailing smoothly as `@PERSON_REFERENCE` walks across sandstone.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera pulls slightly wider as `@PERSON_REFERENCE` pauses beneath a carved archway and catches the floating silk pallu lightly on her forearm.

## Main Production Prompt

### A. Video Objective
Celebrate authentic Indian handloom textile luster and fluid saree movement.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing minimal gold jhumka earrings and classic low floral bun wearing/styling Handwoven ivory Katan silk saree (`@PRODUCT_REFERENCE`) with authentic fine antique-gold zari border and delicate woven pallu motifs.

### D. Environment, Physical Geography & Prop Continuity
Sunlit heritage sandstone haveli courtyard (`@LOCATION_REFERENCE`) with carved arches and warm morning shadows. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal arc gliding gently from tight zari-border macro to graceful full-silhouette turn, 24fps.

### F. Lighting
Warm 4300K morning courtyard sunbeams catching metallic gold zari threads and sandstone warmth.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Tight 50mm tracking shot grazing the intricate antique-gold zari border of `@PRODUCT_REFERENCE` trailing smoothly as `@PERSON_REFERENCE` walks across sandstone.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera pulls slightly wider as `@PERSON_REFERENCE` pauses beneath a carved archway and catches the floating silk pallu lightly on her forearm.

### H. Audio
Crisp rustle of pure Katan silk pleats, soft barefoot/mojri steps on sandstone, and peaceful courtyard birdsong. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid melted garbled metallic patterns, stiff plastic fabric, extra arms, or distorted jewelry.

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
