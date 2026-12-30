# FC-008: The Oatmeal Cashmere Fisherman Knit Morning Stretch

Category: Fashion and Clothing Advertisements
Subcategory: Knitwear & Cozy Essentials
Concept ID: FC-008
Target Audience: Autumn/winter wardrobe shoppers aged 22–55
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Curled calmly beside a sunlit timber window (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pulls cozy ribbed cuffs of an oatmeal cashmere cable-knit sweater (`@PRODUCT_REFERENCE`) slightly over their palms while wrapping fingers around a warm mug.

## Creative Objective

Make lofty tactile softness and pure cashmere warmth palpable through screen.

## Why This Concept Works

Backlit fuzzy cashmere halo fibers + cozy ribbed cuff pull trigger immediate tactile comfort cravings.

## Visual Hook

Macro morning sunbeams reveal soft fuzzy cashmere halo fibers along chunky braided cable-knit stitches.

## Required References

- `@PERSON_REFERENCE`: Wearer (`@PERSON_REFERENCE`) with relaxed natural posture holding a warm stoneware mug.
- `@PRODUCT_REFERENCE`: Plush heavyweight oatmeal 100% cashmere cable-knit fisherman sweater (`@PRODUCT_REFERENCE`) with lofty braided rope stitches and ribbed cuffs.
- `@LOCATION_REFERENCE`: Sunlit timber window seat (`@LOCATION_REFERENCE`) overlooking misty pine trees outside.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Wearer (`@PERSON_REFERENCE`) with relaxed natural posture holding a warm stoneware mug)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit timber window seat (`@LOCATION_REFERENCE`) overlooking misty pine trees outside)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Plush heavyweight oatmeal 100% cashmere cable-knit fisherman sweater (`@PRODUCT_REFERENCE`) with lofty braided rope stitches and ribbed cuffs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 85mm close-up grazing the chunky braided cable-knit texture and sunlit cashmere halo fibers of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tucks thumbs warmly into the ribbed cuffs and lifts a warm ceramic mug gently near chin.

## Main Production Prompt

### A. Video Objective
Make lofty tactile softness and pure cashmere warmth palpable through screen.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Wearer (`@PERSON_REFERENCE`) with relaxed natural posture holding a warm stoneware mug wearing/styling Plush heavyweight oatmeal 100% cashmere cable-knit fisherman sweater (`@PRODUCT_REFERENCE`) with lofty braided rope stitches and ribbed cuffs.

### D. Environment, Physical Geography & Prop Continuity
Sunlit timber window seat (`@LOCATION_REFERENCE`) overlooking misty pine trees outside. Fixed spatial positions throughout.

### E. Cinematography
85mm macro-to-medium prime at 24fps, soft shallow depth of field.

### F. Lighting
Warm 4400K low winter morning sunbeams backlighting delicate cashmere wool halo fibers.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 85mm close-up grazing the chunky braided cable-knit texture and sunlit cashmere halo fibers of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` tucks thumbs warmly into the ribbed cuffs and lifts a warm ceramic mug gently near chin.

### H. Audio
Soft plush wool knit brush, gentle ceramic mug warmth, and peaceful morning room stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat printed sweater texture, stiff acrylic plastic sheen, extra fingers, or garbled mug text.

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
