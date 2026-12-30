# FC-070: The Chalk-Pinstripe Wool Waistcoat Cinch Back Buckle

Category: Fashion and Clothing Advertisements
Subcategory: Bespoke Tailoring & Menswear
Concept ID: FC-070
Target Audience: Tailoring enthusiasts and three-piece suit buyers aged 25–58
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in a sunlit tailoring atelier (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` reaches behind to cinch the silk back-strap of a charcoal chalk-pinstripe wool waistcoat (`@PRODUCT_REFERENCE`) cleanly snug and turns to check the crisp front drape.

## Creative Objective

Highlight traditional three-piece tailoring details and clean waist-sculpting fit.

## Why This Concept Works

Cinching the back waistcoat buckle is an iconic tailored dressing ritual rarely shown well.

## Visual Hook

Fingertips pull a lustrous silk back-strap cleanly through a brushed-steel waistcoat cinch buckle for razor-sharp waist suppression.

## Required References

- `@PERSON_REFERENCE`: Gentleman (`@PERSON_REFERENCE`) wearing a crisp white shirt with rolled sleeves and tailored charcoal trousers.
- `@PRODUCT_REFERENCE`: Bespoke charcoal-navy chalk-pinstripe worsted wool waistcoat (`@PRODUCT_REFERENCE`) with lustrous cupro-silk back panel and brushed-steel cinch buckle.
- `@LOCATION_REFERENCE`: Warm sunlit Savile-Row-inspired oak tailoring atelier (`@LOCATION_REFERENCE`) with wool cloth bolts behind.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gentleman (`@PERSON_REFERENCE`) wearing a crisp white shirt with rolled sleeves and tailored charcoal trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm sunlit Savile-Row-inspired oak tailoring atelier (`@LOCATION_REFERENCE`) with wool cloth bolts behind)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Bespoke charcoal-navy chalk-pinstripe worsted wool waistcoat (`@PRODUCT_REFERENCE`) with lustrous cupro-silk back panel and brushed-steel cinch buckle)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm rear-three-quarter close-up as `@PERSON_REFERENCE` pulls the brushed-steel cinch strap of `@PRODUCT_REFERENCE` snugly inward.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns smoothly toward three-quarter front, revealing the crisp horn-buttoned chalk-pinstripe vest.

## Main Production Prompt

### A. Video Objective
Highlight traditional three-piece tailoring details and clean waist-sculpting fit.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Gentleman (`@PERSON_REFERENCE`) wearing a crisp white shirt with rolled sleeves and tailored charcoal trousers wearing/styling Bespoke charcoal-navy chalk-pinstripe worsted wool waistcoat (`@PRODUCT_REFERENCE`) with lustrous cupro-silk back panel and brushed-steel cinch buckle.

### D. Environment, Physical Geography & Prop Continuity
Warm sunlit Savile-Row-inspired oak tailoring atelier (`@LOCATION_REFERENCE`) with wool cloth bolts behind. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens arcing smoothly from back cinch buckle to crisp three-quarter front, 24fps.

### F. Lighting
Warm morning atelier window light (4800K) grazing chalk-pinstripe worsted wool and cupro-silk sheen.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm rear-three-quarter close-up as `@PERSON_REFERENCE` pulls the brushed-steel cinch strap of `@PRODUCT_REFERENCE` snugly inward.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` turns smoothly toward three-quarter front, revealing the crisp horn-buttoned chalk-pinstripe vest.

### H. Audio
Soft silk back-panel slide, subtle steel buckle click, and quiet oak tailoring room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid wavy crooked pinstripes, shiny cheap polyester back, extra buttons, or distorted hands.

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
