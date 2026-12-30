# LB-084: The Bemberg Cupro Silk Suit Lining Interior Reveal

Category: Luxury Brand Commercials
Subcategory: Bespoke Tailoring & Hidden Luxury
Concept ID: LB-084
Target Audience: Bespoke suit buyers and craftsmanship connoisseurs aged 26–62
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing inside a sunlit tailoring fitting room (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` parts the left front panel of a navy bespoke jacket (`@PRODUCT_REFERENCE`) lightly open, revealing its rich burgundy Bemberg silk interior lining.

## Creative Objective

Celebrate hidden interior tailoring luxury built purely for the wearer.

## Why This Concept Works

Sober exterior wool hiding rich burgundy lining speaks directly to quiet-luxury connoisseurs.

## Visual Hook

Fingertips part a sober navy worsted wool jacket open—revealing luminous deep-burgundy Bemberg silk lining and hand-picked stitching inside.

## Required References

- `@PERSON_REFERENCE`: Gentleman (`@PERSON_REFERENCE`) wearing a crisp white shirt and charcoal trousers.
- `@PRODUCT_REFERENCE`: Bespoke navy worsted wool jacket (`@PRODUCT_REFERENCE`) parted gently open at the breast to reveal lustrous burgundy Bemberg cupro-silk lining and hand-picked French-facing trim.
- `@LOCATION_REFERENCE`: Sunlit oak tailoring fitting room (`@LOCATION_REFERENCE`) in crisp morning light.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gentleman (`@PERSON_REFERENCE`) wearing a crisp white shirt and charcoal trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit oak tailoring fitting room (`@LOCATION_REFERENCE`) in crisp morning light)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bespoke navy worsted wool jacket (`@PRODUCT_REFERENCE`) parted gently open at the breast to reveal lustrous burgundy Bemberg cupro-silk lining and hand-picked French-facing trim)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Clean 50mm shot framing the sober midnight-navy worsted wool exterior of `@PRODUCT_REFERENCE`.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the left lapel gently outward, revealing luminous burgundy Bemberg silk lining and clean piped pocket.

## Main Production Prompt

### A. Video Objective
Celebrate hidden interior tailoring luxury built purely for the wearer.

### B. Visual Style
Photorealistic 24fps quiet-luxury editorial aesthetic, 9:16 framing, natural material patina, restrained grading.

### C. Subject Description & Acting Task
Gentleman (`@PERSON_REFERENCE`) wearing a crisp white shirt and charcoal trousers interacting gracefully with Bespoke navy worsted wool jacket (`@PRODUCT_REFERENCE`) parted gently open at the breast to reveal lustrous burgundy Bemberg cupro-silk lining and hand-picked French-facing trim.

### D. Environment, Physical Geography & Prop Continuity
Sunlit oak tailoring fitting room (`@LOCATION_REFERENCE`) in crisp morning light. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at chest height pushing gently closer, 24fps.

### F. Lighting
Warm crisp morning window light (4800K) catching lustrous burgundy cupro-silk sheen.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Clean 50mm shot framing the sober midnight-navy worsted wool exterior of `@PRODUCT_REFERENCE`.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` draws the left lapel gently outward, revealing luminous burgundy Bemberg silk lining and clean piped pocket.

### H. Audio
Soft fine worsted wool and silky Bemberg lining rustle with quiet fitting-room stillness. No music.

### I. Ending
Final frame holds clean heirloom hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny cheap polyester lining, garbled fake tailor labels, extra pockets, or distorted fingers.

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
- **Duration:** 8 seconds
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
