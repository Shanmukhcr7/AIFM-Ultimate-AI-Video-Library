# FC-023: The 300gsm Boxy Ecru Cotton Tee Collar Macro

Category: Fashion and Clothing Advertisements
Subcategory: Streetwear & Heavyweight Basics
Concept ID: FC-023
Target Audience: Streetwear buyers and minimalist essentials shoppers aged 18–38
Recommended Platform: TikTok / Instagram Reels (9:16)
Duration: 8 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Standing against a sunlit concrete loft wall (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` pinches the thick 1-inch ribbed collar of a 300gsm ecru cotton tee (`@PRODUCT_REFERENCE`) and lets it spring cleanly back flat.

## Creative Objective

Prove heavyweight cotton density and collar structure in 8 seconds.

## Why This Concept Works

Every t-shirt buyer hates thin collars that stretch out; a 300gsm collar snap test sells basics immediately.

## Visual Hook

Fingertips pinch and release a thick 1-inch ribbed collar on a 300gsm ecru tee—snapping cleanly flat with zero bacon-neck sag.

## Required References

- `@PERSON_REFERENCE`: Model (`@PERSON_REFERENCE`) with natural skin texture wearing relaxed dark indigo denim.
- `@PRODUCT_REFERENCE`: Heavyweight 300gsm unbleached ecru organic-cotton boxy t-shirt (`@PRODUCT_REFERENCE`) with thick 1-inch ribbed mock-neck collar and dropped shoulders.
- `@LOCATION_REFERENCE`: Minimalist sunlit concrete loft wall (`@LOCATION_REFERENCE`) with crisp morning window shadow.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Model (`@PERSON_REFERENCE`) with natural skin texture wearing relaxed dark indigo denim)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit concrete loft wall (`@LOCATION_REFERENCE`) with crisp morning window shadow)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Heavyweight 300gsm unbleached ecru organic-cotton boxy t-shirt (`@PRODUCT_REFERENCE`) with thick 1-inch ribbed mock-neck collar and dropped shoulders)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–4s, Scene 2: 4–8s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–4s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (4–8s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–4s):** 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` tugs the thick 1-inch ribbed collar of `@PRODUCT_REFERENCE` gently outward.
- **Scene 2 (4–8s):** 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` releases the collar, which snaps crisply back flat against the collarbone.

## Main Production Prompt

### A. Video Objective
Prove heavyweight cotton density and collar structure in 8 seconds.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Model (`@PERSON_REFERENCE`) with natural skin texture wearing relaxed dark indigo denim wearing/styling Heavyweight 300gsm unbleached ecru organic-cotton boxy t-shirt (`@PRODUCT_REFERENCE`) with thick 1-inch ribbed mock-neck collar and dropped shoulders.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit concrete loft wall (`@LOCATION_REFERENCE`) with crisp morning window shadow. Fixed spatial positions throughout.

### E. Cinematography
85mm chest-to-collar close-up on locked tripod slider, 24fps.

### F. Lighting
Crisp directional morning window light (5000K) grazing unbleached cotton flecks and thick rib knit.

### G. Motion, Physics & Action Timing
- 0–4s: 0–4s: Tight 85mm close-up as `@PERSON_REFERENCE` tugs the thick 1-inch ribbed collar of `@PRODUCT_REFERENCE` gently outward.
- 4–8s: 4–8s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` releases the collar, which snaps crisply back flat against the collarbone.

### H. Audio
Crisp dry heavyweight cotton brush and quiet loft room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid thin translucent fabric, sagging wavy collar, garbled chest logos, or distorted fingers.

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
- **Duration:** 8 seconds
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
