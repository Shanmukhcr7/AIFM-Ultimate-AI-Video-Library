# LB-011: The Gold-Leaf Single-Origin Praline Atelier Reveal

Category: Luxury Brand Commercials
Subcategory: Haute Chocolaterie & Gifting
Concept ID: LB-011
Target Audience: Luxury gifting buyers and fine gastronomy lovers aged 24–60
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a cool Carrara marble patisserie counter (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` uses fine brass tweezers to place a tiny delicate curl of 24k gold leaf gently atop a mirror-gloss dark-chocolate praline (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase mirror-temper sheen and jewel-like haute chocolaterie precision.

## Why This Concept Works

24k gold leaf landing gently on mirror-tempered chocolate triggers immediate luxury gifting desire.

## Visual Hook

Brass tweezers lay one delicate whisper-thin flake of 24k gold leaf smoothly onto a mirror-gloss dark-chocolate dome.

## Required References

- `@PERSON_REFERENCE`: Chocolatier's gloved hand (`@PERSON_REFERENCE`) wearing crisp black nitrile atelier gloves holding brass culinary tweezers.
- `@PRODUCT_REFERENCE`: Mirror-gloss tempered dark-chocolate dome pralines (`@PRODUCT_REFERENCE`) crowned with delicate 24k edible gold leaf nestled in a linen-lined presentation coffret.
- `@LOCATION_REFERENCE`: Cool Carrara marble Parisian patisserie atelier counter (`@LOCATION_REFERENCE`) in soft morning window light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Chocolatier's gloved hand (`@PERSON_REFERENCE`) wearing crisp black nitrile atelier gloves holding brass culinary tweezers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Cool Carrara marble Parisian patisserie atelier counter (`@LOCATION_REFERENCE`) in soft morning window light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Mirror-gloss tempered dark-chocolate dome pralines (`@PRODUCT_REFERENCE`) crowned with delicate 24k edible gold leaf nestled in a linen-lined presentation coffret)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm macro as `@PERSON_REFERENCE` guides brass tweezers carrying delicate 24k gold leaf smoothly toward the center dome of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the gold leaf settles delicately onto the mirror-gloss chocolate dome as tweezers withdraw cleanly.

## Main Production Prompt

### A. Video Objective
Showcase mirror-temper sheen and jewel-like haute chocolaterie precision.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Chocolatier's gloved hand (`@PERSON_REFERENCE`) wearing crisp black nitrile atelier gloves holding brass culinary tweezers interacting gracefully with Mirror-gloss tempered dark-chocolate dome pralines (`@PRODUCT_REFERENCE`) crowned with delicate 24k edible gold leaf nestled in a linen-lined presentation coffret.

### D. Environment, Physical Geography & Prop Continuity
Cool Carrara marble Parisian patisserie atelier counter (`@LOCATION_REFERENCE`) in soft morning window light. Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime at coffret height, 24fps, razor-thin focus on gold leaf.

### F. Lighting
Soft north atelier window light (5200K) creating silky specular highlights on tempered dark chocolate.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm macro as `@PERSON_REFERENCE` guides brass tweezers carrying delicate 24k gold leaf smoothly toward the center dome of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the gold leaf settles delicately onto the mirror-gloss chocolate dome as tweezers withdraw cleanly.

### H. Audio
Ultra-quiet patisserie atelier stillness and subtle soft glove brush. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid melted dull chalky chocolate, garbled box ribbon text, extra tweezers, or distorted gloves.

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
