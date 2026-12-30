# FC-045: The Belted Ivory Double-Faced Cashmere Robe Coat

Category: Fashion and Clothing Advertisements
Subcategory: Luxury Outerwear & Womenswear
Concept ID: FC-045
Target Audience: Quiet-luxury womenswear buyers aged 26–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 15 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly down a crisp limestone winter avenue (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wraps an unlined double-faced ivory cashmere robe coat (`@PRODUCT_REFERENCE`) smoothly around her waist and knots the soft sash effortlessly.

## Creative Objective

Showcase weightless unlined cashmere drape and luminous winter-white luxury.

## Why This Concept Works

Winter-white cashmere moving in crisp city light is the pinnacle of quiet-luxury outerwear.

## Visual Hook

Fingertips draw a cloud-soft ivory cashmere waterfall collar snug against winter breeze and knot the self-belt cleanly.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing cream wide-leg wool trousers and leather gloves.
- `@PRODUCT_REFERENCE`: Sumptuous unlined double-faced ivory pure cashmere robe coat (`@PRODUCT_REFERENCE`) with sweeping waterfall shawl collar and hand-stitched self belt.
- `@LOCATION_REFERENCE`: Quiet sunlit limestone Paris-style winter avenue (`@LOCATION_REFERENCE`) with pale winter sky.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing cream wide-leg wool trousers and leather gloves)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit limestone Paris-style winter avenue (`@LOCATION_REFERENCE`) with pale winter sky)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Sumptuous unlined double-faced ivory pure cashmere robe coat (`@PRODUCT_REFERENCE`) with sweeping waterfall shawl collar and hand-stitched self belt)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–7s, Scene 2: 7–15s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–7s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (7–15s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–7s):** 0–7s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks calmly forward with the ivory waterfall lapels of `@PRODUCT_REFERENCE` draping fluidly.
- **Scene 2 (7–15s):** 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` crosses the wide cashmere sash cleanly at her waist and knots it softly.

## Main Production Prompt

### A. Video Objective
Showcase weightless unlined cashmere drape and luminous winter-white luxury.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing cream wide-leg wool trousers and leather gloves wearing/styling Sumptuous unlined double-faced ivory pure cashmere robe coat (`@PRODUCT_REFERENCE`) with sweeping waterfall shawl collar and hand-stitched self belt.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit limestone Paris-style winter avenue (`@LOCATION_REFERENCE`) with pale winter sky. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking shot moving gently backward ahead of the stride, 24fps.

### F. Lighting
Soft crisp overcast winter daylight (5500K) illuminating plush ivory cashmere pile.

### G. Motion, Physics & Action Timing
- 0–7s: 0–7s: Smooth 50mm tracking shot as `@PERSON_REFERENCE` walks calmly forward with the ivory waterfall lapels of `@PRODUCT_REFERENCE` draping fluidly.
- 7–15s: 7–15s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` crosses the wide cashmere sash cleanly at her waist and knots it softly.

### H. Audio
Whisper-soft cashmere nap brush, gentle leather-sole footsteps on limestone, and crisp winter city air. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff boxy trench coat, shiny synthetic fleece, extra belts, or distorted hands.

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
