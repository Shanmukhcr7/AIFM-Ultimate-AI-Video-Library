# FC-076: The Crisp Ecru Raw Bull-Denim Wide-Leg Stride

Category: Fashion and Clothing Advertisements
Subcategory: Modern Denim & Womenswear
Concept ID: FC-076
Target Audience: Minimalist denim buyers aged 20–45
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Striding calmly down a sunlit concrete-and-oak loft (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` showcases the clean architectural drape of high-rise unbleached-ecru bull-denim wide-leg jeans (`@PRODUCT_REFERENCE`).

## Creative Objective

Show structured heavyweight ecru denim holding shape without clinging.

## Why This Concept Works

Architectural unbleached ecru denim is a perennial warm-and-cool-season wardrobe anchor.

## Visual Hook

Waist-to-floor tracking shot—heavyweight unbleached-ecru bull denim holds a razor-clean architectural column silhouette in motion.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing a tucked fitted black rib tank and black square-toe leather boots.
- `@PRODUCT_REFERENCE`: High-rise architectural unbleached-ecru 13oz bull-denim wide-leg jeans (`@PRODUCT_REFERENCE`) with crisp clean front crease and copper topstitching.
- `@LOCATION_REFERENCE`: Sunlit concrete-and-oak minimalist loft corridor (`@LOCATION_REFERENCE`) with tall window light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing a tucked fitted black rib tank and black square-toe leather boots)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit concrete-and-oak minimalist loft corridor (`@LOCATION_REFERENCE`) with tall window light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (High-rise architectural unbleached-ecru 13oz bull-denim wide-leg jeans (`@PRODUCT_REFERENCE`) with crisp clean front crease and copper topstitching)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm waist-to-boot tracking shot as `@PERSON_REFERENCE` walks forward with crisp wide-leg ecru columns of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses cleanly and slips one thumb into the copper-riveted coin pocket.

## Main Production Prompt

### A. Video Objective
Show structured heavyweight ecru denim holding shape without clinging.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing a tucked fitted black rib tank and black square-toe leather boots wearing/styling High-rise architectural unbleached-ecru 13oz bull-denim wide-leg jeans (`@PRODUCT_REFERENCE`) with crisp clean front crease and copper topstitching.

### D. Environment, Physical Geography & Prop Continuity
Sunlit concrete-and-oak minimalist loft corridor (`@LOCATION_REFERENCE`) with tall window light. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking backward at waist-to-floor framing, 24fps.

### F. Lighting
Bright clean morning window daylight (5200K) grazing unbleached cotton-seed flecks in ecru twill.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm waist-to-boot tracking shot as `@PERSON_REFERENCE` walks forward with crisp wide-leg ecru columns of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses cleanly and slips one thumb into the copper-riveted coin pocket.

### H. Audio
Crisp stiff bull-denim leg brush, solid leather boot heel taps on concrete, and quiet loft ambiance. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thin sagging white leggings, dirty mud stains, extra belt loops, or distorted boots.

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
