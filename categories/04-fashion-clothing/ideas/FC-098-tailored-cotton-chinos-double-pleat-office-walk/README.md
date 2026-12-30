# FC-098: The Crisp Stone Cotton-Twill Pleated Chino Office Walk

Category: Fashion and Clothing Advertisements
Subcategory: Modern Workwear & Menswear
Concept ID: FC-098
Target Audience: Smart-casual office professionals aged 24–52
Recommended Platform: Instagram Reels / YouTube Shorts (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly down a sunlit concrete-and-oak studio corridor (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` showcases the clean tailored drape of high-twist stone pleated chinos (`@PRODUCT_REFERENCE`) paired with a navy merino polo.

## Creative Objective

Show breathable office-ready structure without stiff synthetic stretch sheen.

## Why This Concept Works

High-twist cotton twill drapes like fine wool while staying casual; showing it in motion sells smart-casual effortlessly.

## Visual Hook

Waist-to-shoe tracking shot—high-twist stone cotton-twill chinos hold crisp front pleats and effortless drape in motion.

## Required References

- `@PERSON_REFERENCE`: Architect (`@PERSON_REFERENCE`) wearing a clean navy merino polo and suede loafers.
- `@PRODUCT_REFERENCE`: Crisp stone-beige high-twist compact cotton-twill single-pleated chinos (`@PRODUCT_REFERENCE`) with clean coin pocket and horn waist button.
- `@LOCATION_REFERENCE`: Sunlit minimalist concrete-and-oak architectural studio corridor (`@LOCATION_REFERENCE`).

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Architect (`@PERSON_REFERENCE`) wearing a clean navy merino polo and suede loafers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist concrete-and-oak architectural studio corridor (`@LOCATION_REFERENCE`))
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Crisp stone-beige high-twist compact cotton-twill single-pleated chinos (`@PRODUCT_REFERENCE`) with clean coin pocket and horn waist button)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm waist-to-shoe tracking shot as `@PERSON_REFERENCE` walks steadily down the sunlit corridor wearing `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses cleanly by an oak doorway and slips one hand casually into the slash pocket.

## Main Production Prompt

### A. Video Objective
Show breathable office-ready structure without stiff synthetic stretch sheen.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Architect (`@PERSON_REFERENCE`) wearing a clean navy merino polo and suede loafers wearing/styling Crisp stone-beige high-twist compact cotton-twill single-pleated chinos (`@PRODUCT_REFERENCE`) with clean coin pocket and horn waist button.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist concrete-and-oak architectural studio corridor (`@LOCATION_REFERENCE`). Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking backward at waist-to-shoe height, 24fps.

### F. Lighting
Bright clean morning architectural window light (5100K) sculpting single-pleat front lines.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm waist-to-shoe tracking shot as `@PERSON_REFERENCE` walks steadily down the sunlit corridor wearing `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses cleanly by an oak doorway and slips one hand casually into the slash pocket.

### H. Audio
Crisp dry cotton-twill trouser brush, quiet suede loafer steps on concrete, and calm studio room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid baggy wrinkled cargo pants, shiny synthetic stretch sheen, extra pockets, or distorted hands.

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
