# FC-100: The Bespoke Atelier Lookbook Rack & Tailor Chalk Finale

Category: Fashion and Clothing Advertisements
Subcategory: Atelier Craft & Brand Finale
Concept ID: FC-100
Target Audience: Fashion founders, stylists, and global apparel audiences aged 20–60
Recommended Platform: Instagram Reels / YouTube (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Closing Category 04 inside a sunlit couture atelier (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` slides fingertips lightly across a curated brushed-brass rack (`@PRODUCT_REFERENCE`) of camel wool, ivory silk, and charcoal tailoring before turning calmly toward the tall window.

## Creative Objective

Unite the full fashion category—craft, natural fibers, tailoring, and timeless silhouette—in one serene finale.

## Why This Concept Works

A slow sunlit hand-glide across a cohesive neutral garment rack embodies luxury fashion heritage.

## Visual Hook

Fingertips glide gently across five curated wool, silk, and linen silhouettes hanging on brushed brass in luminous morning atelier sun.

## Required References

- `@PERSON_REFERENCE`: Head tailor (`@PERSON_REFERENCE`) wearing a clean white studio shirt and soft measuring tape draped lightly around neck.
- `@PRODUCT_REFERENCE`: Curated brushed-brass atelier garment rack (`@PRODUCT_REFERENCE`) holding five cohesive neutral-toned tailored wool, silk, and linen pieces on sculpted cedar hangers.
- `@LOCATION_REFERENCE`: Sunlit minimalist Paris-style limestone-and-parquet couture atelier (`@LOCATION_REFERENCE`) with tall morning windows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Head tailor (`@PERSON_REFERENCE`) wearing a clean white studio shirt and soft measuring tape draped lightly around neck)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist Paris-style limestone-and-parquet couture atelier (`@LOCATION_REFERENCE`) with tall morning windows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Curated brushed-brass atelier garment rack (`@PRODUCT_REFERENCE`) holding five cohesive neutral-toned tailored wool, silk, and linen pieces on sculpted cedar hangers)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm lateral glide as `@PERSON_REFERENCE` runs fingertips lightly along the curated camel wool, ivory silk, and charcoal garments on `@PRODUCT_REFERENCE`.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses calmly beside the final tailored jacket sleeve, adjusting its drape gently in warm morning sunbeams.

## Main Production Prompt

### A. Video Objective
Unite the full fashion category—craft, natural fibers, tailoring, and timeless silhouette—in one serene finale.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Head tailor (`@PERSON_REFERENCE`) wearing a clean white studio shirt and soft measuring tape draped lightly around neck wearing/styling Curated brushed-brass atelier garment rack (`@PRODUCT_REFERENCE`) holding five cohesive neutral-toned tailored wool, silk, and linen pieces on sculpted cedar hangers.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist Paris-style limestone-and-parquet couture atelier (`@LOCATION_REFERENCE`) with tall morning windows. Fixed spatial positions throughout.

### E. Cinematography
50mm smooth lateral slider gliding gently past the cedar hangers and fabrics, 24fps.

### F. Lighting
Luminous 4900K tall-window morning sunlight grazing wool, silk, and linen textures.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm lateral glide as `@PERSON_REFERENCE` runs fingertips lightly along the curated camel wool, ivory silk, and charcoal garments on `@PRODUCT_REFERENCE`.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses calmly beside the final tailored jacket sleeve, adjusting its drape gently in warm morning sunbeams.

### H. Audio
Soft rhythmic cedar hanger wood clinks, delicate wool-and-silk sleeve brush, and serene morning atelier stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cluttered chaotic fast-fashion plastic hangers, neon price tags, garbled brand labels, or distorted hands.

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
