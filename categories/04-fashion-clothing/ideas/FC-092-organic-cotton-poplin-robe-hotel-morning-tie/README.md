# FC-092: The Waffle-Weave Organic Cotton Robe Morning Balcony

Category: Fashion and Clothing Advertisements
Subcategory: Loungewear & Spa Essentials
Concept ID: FC-092
Target Audience: Home-spa & luxury loungewear buyers aged 25–58
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Stepping onto a misty morning cedar balcony (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` wraps a heavyweight stone-grey honeycomb waffle robe (`@PRODUCT_REFERENCE`) snugly around her waist and sips warm morning tea.

## Creative Objective

Highlight architectural waffle-weave texture and serene spa-at-home comfort.

## Why This Concept Works

3D honeycomb waffle cotton catches directional morning light far more richly than flat terrycloth.

## Visual Hook

Morning sunbeams graze three-dimensional honeycomb cotton waffle texture as fingertips cinch a plush spa robe snugly.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) with relaxed towel-dried hair holding a warm ceramic tea mug.
- `@PRODUCT_REFERENCE`: Plush heavyweight stone-grey Japanese honeycomb waffle-weave organic cotton robe (`@PRODUCT_REFERENCE`) with wide shawl collar and deep patch pockets.
- `@LOCATION_REFERENCE`: Sunlit minimalist cedar-and-stone spa balcony (`@LOCATION_REFERENCE`) overlooking misty morning pine hills.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) with relaxed towel-dried hair holding a warm ceramic tea mug)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist cedar-and-stone spa balcony (`@LOCATION_REFERENCE`) overlooking misty morning pine hills)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Plush heavyweight stone-grey Japanese honeycomb waffle-weave organic cotton robe (`@PRODUCT_REFERENCE`) with wide shawl collar and deep patch pockets)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Tight 50mm close-up as `@PERSON_REFERENCE` pulls the wide waffle shawl collar of `@PRODUCT_REFERENCE` snugly closed.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` knots the waffle waist belt cleanly and gazes out toward misty pine hills.

## Main Production Prompt

### A. Video Objective
Highlight architectural waffle-weave texture and serene spa-at-home comfort.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) with relaxed towel-dried hair holding a warm ceramic tea mug wearing/styling Plush heavyweight stone-grey Japanese honeycomb waffle-weave organic cotton robe (`@PRODUCT_REFERENCE`) with wide shawl collar and deep patch pockets.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist cedar-and-stone spa balcony (`@LOCATION_REFERENCE`) overlooking misty morning pine hills. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at waist-to-shoulder height, 24fps.

### F. Lighting
Soft warm morning balcony sunlight (4700K) grazing deep honeycomb cotton texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Tight 50mm close-up as `@PERSON_REFERENCE` pulls the wide waffle shawl collar of `@PRODUCT_REFERENCE` snugly closed.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` knots the waffle waist belt cleanly and gazes out toward misty pine hills.

### H. Audio
Soft plush cotton waffle rub, gentle morning breeze, and peaceful hillside birdsong. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat thin bedsheet fabric, shiny polyester satin, extra belts, or distorted hands.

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
