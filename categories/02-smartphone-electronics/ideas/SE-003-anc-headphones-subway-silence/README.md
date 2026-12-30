# SE-003: The ANC Over-Ear Headphones Studio-Silence Reveal

Category: Smartphone and Electronics Advertisements
Subcategory: Audio & Headphones
Concept ID: SE-003
Target Audience: Commuters, audiophiles, and remote workers aged 18–45
Recommended Platform: Instagram Reels / TikTok / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Intermediate
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Suspended on a minimalist brushed-steel stand on a dark walnut studio surface (`@LOCATION_REFERENCE`), a pair of matte-obsidian wireless ANC over-ear headphones with plush memory-foam earcups (`@PRODUCT_REFERENCE`) is revealed through a slow, sculptural 35-degree orbital camera move.

## Creative Objective

Showcase acoustic craftsmanship, anodized headband sliders, and plush earcup comfort.

## Why This Concept Works

Slow orbital lighting over matte leather and brushed steel creates immediate flagship audio desire.

## Visual Hook

Soft amber rim light sweeps across the plush protein-leather earcup contour and anodized metal yoke.

## Required References

- `@PRODUCT_REFERENCE`: Matte-obsidian wireless ANC over-ear headphones with brushed-gunmetal sliders resting upright on a minimalist stand.
- `@LOCATION_REFERENCE`: Dark walnut acoustic studio surface with soft-focus charcoal sound-diffuser wall behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark walnut acoustic studio surface with soft-focus charcoal sound-diffuser wall behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Matte-obsidian wireless ANC over-ear headphones with brushed-gunmetal sliders resting upright on a minimalist stand)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro orbit across the plush earcup stitching and brushed-metal hinge joint.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth pull-back revealing the full symmetrical headphone silhouette centered on its stand.

## Main Production Prompt

### A. Video Objective
Showcase acoustic craftsmanship, anodized headband sliders, and plush earcup comfort.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Matte-obsidian wireless ANC over-ear headphones with brushed-gunmetal sliders resting upright on a minimalist stand.

### D. Environment, Physical Geography & Prop Continuity
Dark walnut acoustic studio surface with soft-focus charcoal sound-diffuser wall behind. Fixed spatial positions throughout.

### E. Cinematography
85mm cinema prime lens on a precision motorized orbit rig, 24fps.

### F. Lighting
Soft overhead key light with warm amber rim light tracing the curved headband and earcup edges.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro orbit across the plush earcup stitching and brushed-metal hinge joint.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, smooth pull-back revealing the full symmetrical headphone silhouette centered on its stand.

### H. Audio
Deep quiet acoustic-booth room tone transitioning into total calm silence. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid asymmetrical earcups, dangling audio cables, warped headband sliders, or harsh blown-out specular glare.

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
- **Why separate sheets first?** Locking subject and set geometry before video generation prevents identity drift and prop warping.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked tripod or precision motorized slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/object and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form creator & flagship electronics commercial patterns (Researched 2026-12-30; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
