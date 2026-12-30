# FC-049: The Unlined Charcoal Herringbone Linen Blazer Push

Category: Fashion and Clothing Advertisements
Subcategory: Modern Tailoring & Unisex
Concept ID: FC-049
Target Audience: Creative directors and smart-casual buyers aged 24–52
Recommended Platform: Instagram Reels / TikTok (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing in a sunlit concrete studio (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` undoes the working horn cuff buttons on an unlined charcoal herringbone blazer (`@PRODUCT_REFERENCE`) and pushes the sleeves smoothly to mid-forearm.

## Creative Objective

Show relaxed unlined tailoring details (surgeon's cuffs) worn effortlessly over a tee.

## Why This Concept Works

Pushing up working surgeon's cuffs is the ultimate sartorial shorthand for relaxed modern tailoring.

## Visual Hook

Fingertips unbutton a functioning surgeon's cuff and push an unlined herringbone linen sleeve casually up the forearm.

## Required References

- `@PERSON_REFERENCE`: Creative director (`@PERSON_REFERENCE`) wearing a crisp white crew tee and minimalist steel watch.
- `@PRODUCT_REFERENCE`: Unlined charcoal-and-slate herringbone linen-silk single-breasted blazer (`@PRODUCT_REFERENCE`) with patch pockets and functioning surgeon's cuffs.
- `@LOCATION_REFERENCE`: Sunlit minimalist architectural concrete studio (`@LOCATION_REFERENCE`) with soft window shadows.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Creative director (`@PERSON_REFERENCE`) wearing a crisp white crew tee and minimalist steel watch)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit minimalist architectural concrete studio (`@LOCATION_REFERENCE`) with soft window shadows)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Unlined charcoal-and-slate herringbone linen-silk single-breasted blazer (`@PRODUCT_REFERENCE`) with patch pockets and functioning surgeon's cuffs)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` unbuttons the working horn cuff button on `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pushes the unlined sleeve cleanly to mid-forearm, revealing the minimalist steel watch.

## Main Production Prompt

### A. Video Objective
Show relaxed unlined tailoring details (surgeon's cuffs) worn effortlessly over a tee.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Creative director (`@PERSON_REFERENCE`) wearing a crisp white crew tee and minimalist steel watch wearing/styling Unlined charcoal-and-slate herringbone linen-silk single-breasted blazer (`@PRODUCT_REFERENCE`) with patch pockets and functioning surgeon's cuffs.

### D. Environment, Physical Geography & Prop Continuity
Sunlit minimalist architectural concrete studio (`@LOCATION_REFERENCE`) with soft window shadows. Fixed spatial positions throughout.

### E. Cinematography
50mm cinema lens at forearm-to-chest framing, 24fps.

### F. Lighting
Soft natural studio window light (5200K) grazing fine charcoal herringbone texture.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up as `@PERSON_REFERENCE` unbuttons the working horn cuff button on `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pushes the unlined sleeve cleanly to mid-forearm, revealing the minimalist steel watch.

### H. Audio
Crisp dry linen-silk sleeve brush, subtle horn button tap, and quiet architectural studio tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid stiff shoulder-padded suit armor, crooked herringbone pattern, extra buttons, or distorted hands.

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
