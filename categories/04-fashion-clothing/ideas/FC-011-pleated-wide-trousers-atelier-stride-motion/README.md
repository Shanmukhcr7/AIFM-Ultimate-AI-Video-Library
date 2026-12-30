# FC-011: The Double-Pleated Charcoal Wool Trousers Studio Stride

Category: Fashion and Clothing Advertisements
Subcategory: Tailored Menswear & Unisex
Concept ID: FC-011
Target Audience: Sartorial dressers and modern office buyers aged 24–50
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly across a sunlit plaster-and-oak studio (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` showcases the fluid drape and crisp front crease of high-waisted double-pleated charcoal wool trousers (`@PRODUCT_REFERENCE`).

## Creative Objective

Show drape, airflow, and effortless tailoring movement impossible in stiff skinny cuts.

## Why This Concept Works

Watching real tropical wool ripple smoothly down the leg sells wide-leg tailoring instantly.

## Visual Hook

Waist-to-ankle tracking shot showing crisp double front pleats opening and closing fluidly with every relaxed studio step.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) wearing a tucked crisp white cotton tee and thin black leather dress belt.
- `@PRODUCT_REFERENCE`: High-waisted double-pleated charcoal tropical-wool wide-leg tailored trousers (`@PRODUCT_REFERENCE`) with horn waist-tab adjusters.
- `@LOCATION_REFERENCE`: Minimalist sunlit loft photography studio (`@LOCATION_REFERENCE`) with warm pale oak floor and plaster backdrop.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) wearing a tucked crisp white cotton tee and thin black leather dress belt)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit loft photography studio (`@LOCATION_REFERENCE`) with warm pale oak floor and plaster backdrop)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (High-waisted double-pleated charcoal tropical-wool wide-leg tailored trousers (`@PRODUCT_REFERENCE`) with horn waist-tab adjusters)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm waist-to-ankle shot as `@PERSON_REFERENCE` begins walking forward, crisp double pleats of `@PRODUCT_REFERENCE` catching soft light.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses cleanly with one hand resting lightly near the horn side-tab adjuster as wool drape settles.

## Main Production Prompt

### A. Video Objective
Show drape, airflow, and effortless tailoring movement impossible in stiff skinny cuts.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) wearing a tucked crisp white cotton tee and thin black leather dress belt wearing/styling High-waisted double-pleated charcoal tropical-wool wide-leg tailored trousers (`@PRODUCT_REFERENCE`) with horn waist-tab adjusters.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit loft photography studio (`@LOCATION_REFERENCE`) with warm pale oak floor and plaster backdrop. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal backward tracking shot framing waist to shoes, 24fps.

### F. Lighting
Soft directional north studio skylight (5300K) sculpting crisp trouser pleats and crease shadows.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm waist-to-ankle shot as `@PERSON_REFERENCE` begins walking forward, crisp double pleats of `@PRODUCT_REFERENCE` catching soft light.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses cleanly with one hand resting lightly near the horn side-tab adjuster as wool drape settles.

### H. Audio
Soft tropical wool leg-sweep whisper and clean leather-sole footsteps on pale oak flooring. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff baggy wrinkled jeans look, crooked pleats, extra belt loops, or distorted hands.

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
