# FC-052: The Midnight Velvet Evening Slipper Marble Step

Category: Fashion and Clothing Advertisements
Subcategory: Formal Footwear & Eveningwear
Concept ID: FC-052
Target Audience: Black-tie attendees and luxury footwear buyers aged 24–60
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly across a warm-lit checkered marble foyer (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steps smoothly in midnight-navy cotton-velvet evening slippers (`@PRODUCT_REFERENCE`) beneath crisp silk-striped trousers.

## Creative Objective

Highlight plush velvet luster and effortless black-tie evening poise.

## Why This Concept Works

Checkered marble + silk trouser stripe + velvet slipper creates instant formal glamour.

## Visual Hook

Low ankle-level glide—silk grosgrain trouser stripes fall cleanly over plush midnight-navy velvet evening slippers on checkered marble.

## Required References

- `@PERSON_REFERENCE`: Gentleman's lower legs (`@PERSON_REFERENCE`) wearing crisp midnight-black barathea wool evening trousers with silk grosgrain side stripe.
- `@PRODUCT_REFERENCE`: Hand-lasted midnight-navy cotton-velvet wholecut evening slippers (`@PRODUCT_REFERENCE`) with grosgrain trim and thin leather sole.
- `@LOCATION_REFERENCE`: Warm evening black-and-white checkered marble grand foyer (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gentleman's lower legs (`@PERSON_REFERENCE`) wearing crisp midnight-black barathea wool evening trousers with silk grosgrain side stripe)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Warm evening black-and-white checkered marble grand foyer (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-lasted midnight-navy cotton-velvet wholecut evening slippers (`@PRODUCT_REFERENCE`) with grosgrain trim and thin leather sole)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm side-tracking shot capturing `@PRODUCT_REFERENCE` gliding cleanly across checkered marble.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer pauses calmly at the marble staircase base, catching soft velvet luster.

## Main Production Prompt

### A. Video Objective
Highlight plush velvet luster and effortless black-tie evening poise.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Gentleman's lower legs (`@PERSON_REFERENCE`) wearing crisp midnight-black barathea wool evening trousers with silk grosgrain side stripe wearing/styling Hand-lasted midnight-navy cotton-velvet wholecut evening slippers (`@PRODUCT_REFERENCE`) with grosgrain trim and thin leather sole.

### D. Environment, Physical Geography & Prop Continuity
Warm evening black-and-white checkered marble grand foyer (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm low floor-level gimbal tracking beside the stride, 24fps.

### F. Lighting
Warm 3300K evening chandelier bounce light grazing plush velvet pile and polished marble.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm side-tracking shot capturing `@PRODUCT_REFERENCE` gliding cleanly across checkered marble.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the wearer pauses calmly at the marble staircase base, catching soft velvet luster.

### H. Audio
Crisp thin leather-sole tap on polished marble and serene grand evening foyer stillness. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic patent shoes, extra feet, crooked marble grid, or distorted ankles.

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
