# SE-004: The Aluminum Mechanical Keyboard Keycap Desk Macro

Category: Smartphone and Electronics Advertisements
Subcategory: PC Peripherals & Keyboards
Concept ID: SE-004
Target Audience: Programmers, custom-keyboard enthusiasts, and gamers aged 18–40
Recommended Platform: TikTok / YouTube Shorts / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Resting flat on a dark felt desk mat atop warm walnut wood (`@LOCATION_REFERENCE`), a compact 75% CNC-machined anodized-silver mechanical keyboard with clean blank/minimalist PBT keycaps (`@PRODUCT_REFERENCE`, wireless so zero cables) is captured in a silky low-angle macro glide.

## Creative Objective

Showcase CNC-milled aluminum weight, crisp keycap alignment, and clean minimalist desk setup appeal.

## Why This Concept Works

Custom mechanical keyboard macros are massive ASMR/tech-desk hits. Keeping keycap legends minimalist or blank avoids scrambled letter artifacts.

## Visual Hook

Low-angle 85mm macro lens glides just above the sculpted rows of matte PBT keycaps and chamfered silver aluminum case.

## Required References

- `@PRODUCT_REFERENCE`: Compact 75% CNC-anodized silver aluminum wireless mechanical keyboard with matte charcoal-and-cream PBT keycaps.
- `@LOCATION_REFERENCE`: Dark charcoal wool-felt desk mat on a warm walnut desk with soft-focus acoustic wall behind (zero cables).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 0 human characters (product/hardware-focused commercial)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Dark charcoal wool-felt desk mat on a warm walnut desk with soft-focus acoustic wall behind (zero cables))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Compact 75% CNC-anodized silver aluminum wireless mechanical keyboard with matte charcoal-and-cream PBT keycaps)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character / Hero Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low-angle 85mm macro slider pass skimming left-to-right across the crisp keycap rows and brushed aluminum bezel.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle rise to a clean 45-degree hero three-quarter view of the full keyboard.

## Main Production Prompt

### A. Video Objective
Showcase CNC-milled aluminum weight, crisp keycap alignment, and clean minimalist desk setup appeal.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Compact 75% CNC-anodized silver aluminum wireless mechanical keyboard with matte charcoal-and-cream PBT keycaps.

### D. Environment, Physical Geography & Prop Continuity
Dark charcoal wool-felt desk mat on a warm walnut desk with soft-focus acoustic wall behind (zero cables). Fixed spatial positions throughout.

### E. Cinematography
85mm macro cinema lens on a motorized slider, shallow depth of field, 24fps.

### F. Lighting
Warm morning window key light from camera-left with soft desk-lamp fill catching the aluminum chamfer.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low-angle 85mm macro slider pass skimming left-to-right across the crisp keycap rows and brushed aluminum bezel.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, gentle rise to a clean 45-degree hero three-quarter view of the full keyboard.

### H. Audio
Quiet room tone with subtle tactile mechanical key-thock foley. No dialogue, no music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid garbled keycap letters, crooked or melting keys, dangling USB-C cables, or flickering LED backlights.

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
