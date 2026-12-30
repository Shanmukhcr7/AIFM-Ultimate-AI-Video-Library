# BS-095: The Solid Brush-Cleaning Soap & Silicone Mat Swirl

Category: Beauty and Skincare Advertisements
Subcategory: Makeup Brush Care & Hygiene
Concept ID: BS-095
Target Audience: Makeup lovers and pro artists aged 18–50
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

At a sunlit bathroom basin (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` swirls a bronzer-dusted makeup brush (`@PRODUCT_REFERENCE`) gently over a textured silicone cleaning pad with clear botanical soap and rinses it spotless under cool water.

## Creative Objective

Showcase effortless gentle brush hygiene that preserves soft bristles.

## Why This Concept Works

Makeup brush deep-clean rinse videos are universally satisfying 'clean-tok' staples.

## Visual Hook

Watch foundation and bronzer wash cleanly out of plush brush bristles in five calm seconds—leaving snow-white tips.

## Required References

- `@PERSON_REFERENCE`: Hand (`@PERSON_REFERENCE`) with natural skin texture over a sunlit ceramic sink.
- `@PRODUCT_REFERENCE`: Fluffy powder brush (`@PRODUCT_REFERENCE`) swirled across a textured matte-sage silicone cleaning mat with botanical brush soap before rinsing crystal clean.
- `@LOCATION_REFERENCE`: Sunlit minimalist white ceramic bathroom basin (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Hand (`@PERSON_REFERENCE`) with natural skin texture over a sunlit ceramic sink)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist white ceramic bathroom basin (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Fluffy powder brush (`@PRODUCT_REFERENCE`) swirled across a textured matte-sage silicone cleaning mat with botanical brush soap before rinsing crystal clean)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` swirls `@PRODUCT_REFERENCE` gently across the textured sage silicone pad in warm soapy lather.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear running tap water rinses `@PRODUCT_REFERENCE` completely spotless and fluffy.

## Main Production Prompt

### A. Video Objective
Showcase effortless gentle brush hygiene that preserves soft bristles.

### B. Visual Style
Photorealistic 24fps clean-beauty editorial aesthetic, 9:16 framing, natural unretouched skin pores, realistic liquid/cream physics.

### C. Subject Description & Acting Task
Hand (`@PERSON_REFERENCE`) with natural skin texture over a sunlit ceramic sink applying/demonstrating Fluffy powder brush (`@PRODUCT_REFERENCE`) swirled across a textured matte-sage silicone cleaning mat with botanical brush soap before rinsing crystal clean.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist white ceramic bathroom basin (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
85mm macro prime angled over the textured silicone pad and tap stream, 24fps.

### F. Lighting
Bright clean morning window light (5100K) catching clear rinse water and spotless bristles.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up as `@PERSON_REFERENCE` swirls `@PRODUCT_REFERENCE` gently across the textured sage silicone pad in warm soapy lather.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, clear running tap water rinses `@PRODUCT_REFERENCE` completely spotless and fluffy.

### H. Audio
Soft rhythmic bristle-on-silicone swirl followed by crisp clear tap water rinse. No music.

### I. Ending
Final frame holds clean luminous skin/product hero composition with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid splayed damaged frayed bristles, murky brown sink flood, garbled soap tin text, or distorted fingers.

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

- **Formula:** `[CHARACTER/PRODUCT SHEET] + [LOCATION SHEET] + [SCENE CONTINUITY LOCK] + [OPTICS/LIGHT] + [TIMED ACTION] + [RAW AUDIO]`
- **Why separate sheets first?** Locking natural skin texture, pore detail, and packaging geometry before video generation prevents plastic skin smoothing.

## Recommended Settings

- **Aspect Ratio:** 9:16
- **Duration:** 10 seconds
- **Camera Motion:** Locked macro tripod or smooth precision slider
- **Testing Status:** Optimised but untested across Happy Wan, Seedance, and Kling.

## Common Mistakes

- Generating video without first creating the character/product and location sheets.
- Skipping `@PREVIOUS_SCENE_LAST_FRAME` between Scene 1 and Scene 2.

## Improvement Tips

- Reuse the exact same reference sheets across campaign variations for instant visual consistency.
- Add brand typography and sound mixing cleanly in post-production.

## Research References

- Observed Format: Viral short-form clean-beauty & skincare commercial patterns (Researched 2026-12-31; original concept).

## Quality Status

Research status: Completed (trend pattern verified)
Prompt status: Completed
Model testing status: Optimised but untested
