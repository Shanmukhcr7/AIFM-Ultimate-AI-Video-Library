# AV-004: The Hand-Stitched Saddle Leather Cabin Soft-Close

Category: Automobile and Vehicle Commercials
Subcategory: Luxury Interior & Craftsmanship
Concept ID: AV-004
Target Audience: Executive sedan buyers and automotive interior designers aged 30–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Inside a sunlit architectural porte-cochère (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` glides fingertips gently across the open-pore walnut and quilted saddle-leather door trim (`@PRODUCT_REFERENCE`) before closing the heavy door to a soft-close hush.

## Creative Objective

Sell tactile cabin serenity and bank-vault acoustic isolation.

## Why This Concept Works

Every luxury buyer tests a car by the solid thud of its door close; capturing that acoustic hush sells refinement.

## Visual Hook

Fingertips trace hand-stitched saddle Nappa leather before a heavy bank-vault door pulls itself silently flush.

## Required References

- `@PERSON_REFERENCE`: Executive's hand (`@PERSON_REFERENCE`) wearing a clean charcoal tailored suit cuff and minimalist steel wristwatch.
- `@PRODUCT_REFERENCE`: Bespoke saddle-tan quilted Nappa leather & open-pore walnut luxury sedan interior (`@PRODUCT_REFERENCE`) with machined aluminum speaker grille.
- `@LOCATION_REFERENCE`: Quiet sunlit architectural concrete porte-cochère driveway (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Executive's hand (`@PERSON_REFERENCE`) wearing a clean charcoal tailored suit cuff and minimalist steel wristwatch)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Quiet sunlit architectural concrete porte-cochère driveway (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bespoke saddle-tan quilted Nappa leather & open-pore walnut luxury sedan interior (`@PRODUCT_REFERENCE`) with machined aluminum speaker grille)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lightly brushes fingertips along the saddle-tan leather bolster and machined aluminum speaker grille of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the heavy door swings smoothly shut and pulls itself silently flush via motorized soft-close latch.

## Main Production Prompt

### A. Video Objective
Sell tactile cabin serenity and bank-vault acoustic isolation.

### B. Visual Style
Photorealistic 24fps commercial aesthetic, 9:16 framing, natural texture, realistic reflections, restrained grading.

### C. Subject Description & Acting Task
Executive's hand (`@PERSON_REFERENCE`) wearing a clean charcoal tailored suit cuff and minimalist steel wristwatch interacting naturally with Bespoke saddle-tan quilted Nappa leather & open-pore walnut luxury sedan interior (`@PRODUCT_REFERENCE`) with machined aluminum speaker grille.

### D. Environment, Physical Geography & Prop Continuity
Quiet sunlit architectural concrete porte-cochère driveway (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm interior-to-exterior macro prime at 24fps, crisp stitching focus.

### F. Lighting
Soft diffused architectural daylight (5000K) grazing fine leather grain and matte open-pore walnut.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` lightly brushes fingertips along the saddle-tan leather bolster and machined aluminum speaker grille of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the heavy door swings smoothly shut and pulls itself silently flush via motorized soft-close latch.

### H. Audio
Soft leather brush, deep bank-vault door seal thump, and sudden whisper-quiet cabin isolation silence. No music.

### I. Ending
Final frame holds clean hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid crooked leather stitching, garbled dashboard screen UI, plastic chrome glare, or distorted fingers.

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

- Observed Format: Viral short-form creator & commercial showcase patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
