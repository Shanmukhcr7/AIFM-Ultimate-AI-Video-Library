# JW-074: The Sleeping Beauty Turquoise & 18K Gold Bead Strand

Category: Jewellery Advertisements
Subcategory: Everyday Fine & Stacking
Concept ID: JW-074
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Target Audience: Resort luxury shoppers and colored-gemstone lovers aged 24–58
Recommended Platform: Instagram Reels / TikTok (9:16)
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Draped across sunlit Mediterranean travertine (`@LOCATION_REFERENCE`), a Sleeping Beauty turquoise and 18K gold rondelle necklace (`@PRODUCT_REFERENCE`) glows vividly in coastal afternoon sun.

## Visual Hook

Pure robin's-egg blue turquoise beads alternate with warm 18K gold rondelles across sunlit Mediterranean travertine.

## Creative Objective

Sell vibrant coastal summer color paired with solid gold craft.

## Why This Concept Works

Pure sky-blue turquoise + warm 18K gold on sunlit travertine screams Mediterranean summer.

## Required References

- `@PRODUCT_REFERENCE` (required): Hand-knotted robin's-egg blue Sleeping Beauty turquoise bead necklace (`@PRODUCT_REFERENCE`) spaced with brushed 18K yellow-gold rondelles
- `@LOCATION_REFERENCE` (required): Sunlit porous Mediterranean travertine ledge (`@LOCATION_REFERENCE`) overlooking blurred blue coast
- `@PREVIOUS_SCENE_LAST_FRAME` (Scene 2 anchor): Last frame exported from Scene 1 to lock exact lighting and spatial continuity.

## Expected Production Requirements

- 9:16 frame (or matched platform aspect), 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 (environment/hero subject only)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit porous Mediterranean travertine ledge (`@LOCATION_REFERENCE`) overlooking blurred blue coast)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-knotted robin's-egg blue Sleeping Beauty turquoise bead necklace (`@PRODUCT_REFERENCE`) spaced with brushed 18K yellow-gold rondelles)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

Scene 1 (0–4s):
Duration: 4 seconds.
0–4s: Tight 100mm close-up tracing smooth robin's-egg blue beads and brushed gold `@PRODUCT_REFERENCE`.

Scene 2 (4–8s):
Duration: 4 seconds.
4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles framing sun-drenched travertine texture and warm gold clasp.

## Main Production Prompt

### A. Video Objective
Sell vibrant coastal summer color paired with solid gold craft.

### B. Visual Style
Photorealistic 24fps live-action commercial aesthetic with natural texture, restrained color grading, and authentic motion blur.

### C. Subject Description & Acting Task
Hand-knotted robin's-egg blue Sleeping Beauty turquoise bead necklace (`@PRODUCT_REFERENCE`) spaced with brushed 18K yellow-gold rondelles.

### D. Environment, Physical Geography & Prop Continuity
Sunlit porous Mediterranean travertine ledge (`@LOCATION_REFERENCE`) overlooking blurred blue coast. Stationary props and surfaces remain locked across the entire shot.

### E. Cinematography
100mm macro prime gliding slowly along alternating blue-and-gold bead curve, 24fps.

### F. Lighting
Warm 4500K coastal afternoon sun highlighting robin's-egg blue saturation.

### G. Motion, Physics & Action Timing
0–4s: Tight 100mm close-up tracing smooth robin's-egg blue beads and brushed gold `@PRODUCT_REFERENCE`. 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles framing sun-drenched travertine texture and warm gold clasp.

### H. Audio
Gentle distant summer coastal breeze. No music.

### I. Ending
Clean, balanced hero composition at 8s holding crisp focus on `@PRODUCT_REFERENCE`.

### J. Negative Instructions & Continuity Lock
Avoid chalky dyed porous green plastic beads, messy frayed knotted string, garbled tags, or flickering stone.

## Happy Wan Prompt

Follow [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) using Happy Wan Image-to-Video / Reference-to-Video with `@PRODUCT_REFERENCE`, `@LOCATION_REFERENCE`, and `@PREVIOUS_SCENE_LAST_FRAME` for Scene 2. Keep camera speed smooth and natural.

## Seedance Prompt

Use [scene-01.md](prompts/scenes/scene-01.md) and [scene-02.md](prompts/scenes/scene-02.md) with Seedance Image-to-Video / Multi-Reference input, locking `@PRODUCT_REFERENCE` geometry and `@LOCATION_REFERENCE` lighting across both clips.

## Kling Prompt

Supply `@PRODUCT_REFERENCE` and `@LOCATION_REFERENCE` as Kling reference elements and run [scene-01.md](prompts/scenes/scene-01.md), then pass the exported end frame as `@PREVIOUS_SCENE_LAST_FRAME` into [scene-02.md](prompts/scenes/scene-02.md).

## Recommended Settings

- Aspect Ratio: 9:16 (or platform-matched per Recommended Platform above)
- Frame Rate: 24fps
- Clip Structure: Two sequential 4s / 4s generations chained via `@PREVIOUS_SCENE_LAST_FRAME`

## How to Generate

1. Generate or stage `@LOCATION_REFERENCE` first using [location-sheet.md](prompts/location/location-sheet.md) with zero people or hero clutter.
2. Generate `@PRODUCT_REFERENCE` / talent sheet using [character-sheet.md](prompts/character-sheets/character-sheet.md).
3. Run [scene-01.md](prompts/scenes/scene-01.md) using Image-to-Video / Reference-to-Video.
4. Export the crisp last frame of Scene 1 as `@PREVIOUS_SCENE_LAST_FRAME` and run [scene-02.md](prompts/scenes/scene-02.md).
5. Always obtain explicit written consent before using any real person's likeness or cloned voice (`@PERSON_REFERENCE` / `@VOICE_REFERENCE`).

## Prompt Engineering Breakdown

- **Reference Separation:** Locking `@LOCATION_REFERENCE` independently from `@PRODUCT_REFERENCE` prevents set geometry from warping when camera movement begins.
- **Last-Frame Chaining:** `@PREVIOUS_SCENE_LAST_FRAME` eliminates jarring exposure jumps between Scene 1 and Scene 2.
- **Raw Audio Discipline:** Explicit foley and ambient room tone prevent synthetic stock-music hallucinations.

## Common Mistakes

- Overcrowding the first prompt with multiple camera moves at once.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` when transitioning to Scene 2, causing lighting or prop drift.
- Leaving negative constraints generic instead of targeting category-specific failure modes.

## Improvement Tips

- If motion feels rushed, trim secondary background action and emphasize 24fps 180-degree shutter smoothness.
- If texture softens on the hero subject, tighten the lens focal length description and anchor with a cleaner keyframe still.

## Research References

- Inspired by 2026 Sleeping Beauty turquoise 18K gold resort Reels. (AIFM taxonomy research, 2026). Original concept transformed for AI video instruction.

## Quality Status

Research status: Completed
Prompt status: Completed
Model testing status: Optimised but untested
