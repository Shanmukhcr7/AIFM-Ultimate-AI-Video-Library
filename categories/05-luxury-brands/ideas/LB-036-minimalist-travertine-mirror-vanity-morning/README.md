# LB-036: The Fluted Oak & Travertine Architectural Vanity

Category: Luxury Brand Commercials
Subcategory: Luxury Bath & Architecture
Concept ID: LB-036
Target Audience: Interior architects and luxury residential buyers aged 28–60
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a serene sunlit bath suite (`@LOCATION_REFERENCE`), warm morning skylight sweeps calmly across a bespoke fluted white-oak and honed-travertine vanity (`@PRODUCT_REFERENCE`) as a warm recessed mirror halo glows softly.

## Creative Objective

Showcase warm organic architectural minimalism in bespoke residential interiors.

## Why This Concept Works

Fluted oak + honed travertine + soft recessed mirror glow is the defining luxury bath palette.

## Visual Hook

Soft morning skylight glides over fluted white-oak tambour doors and honed travertine stone in serene architectural symmetry.

## Required References

- `@PRODUCT_REFERENCE`: Bespoke fluted white-oak vanity cabinet (`@PRODUCT_REFERENCE`) topped with honed travertine integrated basin and warm backlit bronze-framed mirror.
- `@LOCATION_REFERENCE`: Sunlit minimalist architectural primary bath suite (`@LOCATION_REFERENCE`) with soft morning skylight.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (object/architecture-focused luxury commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist architectural primary bath suite (`@LOCATION_REFERENCE`) with soft morning skylight)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bespoke fluted white-oak vanity cabinet (`@PRODUCT_REFERENCE`) topped with honed travertine integrated basin and warm backlit bronze-framed mirror)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 35mm architectural glide past the fluted white-oak slats and honed-travertine basin lip of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles into symmetrical vanity framing as the warm bronze mirror perimeter halo illuminates softly.

## Main Production Prompt

### A. Video Objective
Showcase warm organic architectural minimalism in bespoke residential interiors.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Bespoke fluted white-oak vanity cabinet (`@PRODUCT_REFERENCE`) topped with honed travertine integrated basin and warm backlit bronze-framed mirror.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist architectural primary bath suite (`@LOCATION_REFERENCE`) with soft morning skylight. Fixed spatial positions throughout.

### E. Cinematography
35mm architectural slider gliding smoothly parallel to the vanity wall, 24fps.

### F. Lighting
Soft warm morning skylight (4900K) + 2800K warm indirect halo behind the bronze mirror.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 35mm architectural glide past the fluted white-oak slats and honed-travertine basin lip of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, camera settles into symmetrical vanity framing as the warm bronze mirror perimeter halo illuminates softly.

### H. Audio
Peaceful quiet morning sanctuary stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid cluttered plastic toothbrush cups, harsh white clinical fluorescents, crooked vertical flutes, or garbled mirror reflections.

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

- **Formula:** `[CHARACTER/OBJECT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking fine materials (gold, crystal, cashmere, bridle leather) and architectural light before video generation prevents texture shimmer.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Ultra-smooth motorized slider or stabilized gimbal
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across maison campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form quiet-luxury & heritage maison commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
