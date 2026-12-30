# FC-005: The Snuff-Suede Goodyear-Welted Chelsea Boot Stride

Category: Fashion and Clothing Advertisements
Subcategory: Footwear & Leathercraft
Concept ID: FC-005
Target Audience: Menswear & footwear buyers aged 22–52
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Striding briskly along a damp cobblestone sidewalk (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` steps cleanly through golden autumn leaves wearing Goodyear-welted snuff-suede Chelsea boots (`@PRODUCT_REFERENCE`).

## Creative Objective

Showcase velvety suede nap, trouser-hem drape, and solid Goodyear-welt sole craft.

## Why This Concept Works

Low ankle-height tracking shots immediately highlight boot silhouette and trouser break.

## Visual Hook

Low ankle-level tracking glide—hand-lasted snuff suede boots step crisply across damp cobblestones and golden autumn leaves.

## Required References

- `@PERSON_REFERENCE`: Wearer's lower legs (`@PERSON_REFERENCE`) wearing tailored charcoal wool-flannel trousers.
- `@PRODUCT_REFERENCE`: Hand-lasted snuff-brown water-repellent calf-suede Chelsea boots (`@PRODUCT_REFERENCE`) with dark elastic side gussets and stacked leather heel.
- `@LOCATION_REFERENCE`: Damp autumn cobblestone city sidewalk (`@LOCATION_REFERENCE`) scattered with crisp golden plane-tree leaves.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Wearer's lower legs (`@PERSON_REFERENCE`) wearing tailored charcoal wool-flannel trousers)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Damp autumn cobblestone city sidewalk (`@LOCATION_REFERENCE`) scattered with crisp golden plane-tree leaves)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Hand-lasted snuff-brown water-repellent calf-suede Chelsea boots (`@PRODUCT_REFERENCE`) with dark elastic side gussets and stacked leather heel)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Low 50mm side-tracking shot capturing `@PRODUCT_REFERENCE` stepping firmly onto damp stone cobbles beneath clean wool trouser drape.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the boots pause cleanly beside a golden leaf cluster before pivoting smoothly forward.

## Main Production Prompt

### A. Video Objective
Showcase velvety suede nap, trouser-hem drape, and solid Goodyear-welt sole craft.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Wearer's lower legs (`@PERSON_REFERENCE`) wearing tailored charcoal wool-flannel trousers wearing/styling Hand-lasted snuff-brown water-repellent calf-suede Chelsea boots (`@PRODUCT_REFERENCE`) with dark elastic side gussets and stacked leather heel.

### D. Environment, Physical Geography & Prop Continuity
Damp autumn cobblestone city sidewalk (`@LOCATION_REFERENCE`) scattered with crisp golden plane-tree leaves. Fixed spatial positions throughout.

### E. Cinematography
50mm low ankle-height gimbal tracking sideways alongside the stride, 24fps.

### F. Lighting
Warm crisp morning street light (4800K) grazing velvety snuff-brown suede texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Low 50mm side-tracking shot capturing `@PRODUCT_REFERENCE` stepping firmly onto damp stone cobbles beneath clean wool trouser drape.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, the boots pause cleanly beside a golden leaf cluster before pivoting smoothly forward.

### H. Audio
Crisp stacked-leather heel tap on stone cobbles, dry autumn leaf crunch, and quiet morning street ambiance. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid shiny plastic rubber boots, shifting elastic gussets, extra feet, or distorted trouser legs.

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
