# FC-022: The Ivory Silk Charmeuse Wrap Blouse Gallery Walk

Category: Fashion and Clothing Advertisements
Subcategory: Womenswear & Work Couture
Concept ID: FC-022
Target Audience: Creative professionals and luxury workwear buyers aged 25–50
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Walking calmly through a sunlit contemporary art gallery (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` smooths the self-tie waist sash of an ivory silk-charmeuse wrap blouse (`@PRODUCT_REFERENCE`), catching soft skylight across its billowing sleeves.

## Creative Objective

Show fluid silk movement paired with tailored espresso trousers for modern workwear.

## Why This Concept Works

Soft skylight over ivory silk charmeuse in a minimalist gallery creates effortless editorial authority.

## Visual Hook

Soft gallery skylight glides across fluid ivory silk bishop sleeves as a curator walks calmly past minimalist plaster walls.

## Required References

- `@PERSON_REFERENCE`: Gallery curator (`@PERSON_REFERENCE`) wearing high-waisted espresso wool trousers and minimal gold studs.
- `@PRODUCT_REFERENCE`: Lustrous ivory silk-charmeuse wrap blouse (`@PRODUCT_REFERENCE`) with fluid bishop sleeves and tailored self-tie waist sash.
- `@LOCATION_REFERENCE`: Minimalist sunlit white-plaster contemporary art gallery (`@LOCATION_REFERENCE`) with smooth poured concrete floor.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Gallery curator (`@PERSON_REFERENCE`) wearing high-waisted espresso wool trousers and minimal gold studs)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Minimalist sunlit white-plaster contemporary art gallery (`@LOCATION_REFERENCE`) with smooth poured concrete floor)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Lustrous ivory silk-charmeuse wrap blouse (`@PRODUCT_REFERENCE`) with fluid bishop sleeves and tailored self-tie waist sash)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` walks steadily across the concrete gallery floor with billowing bishop sleeves catching light.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently and adjusts the trailing silk waist sash cleanly.

## Main Production Prompt

### A. Video Objective
Show fluid silk movement paired with tailored espresso trousers for modern workwear.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Gallery curator (`@PERSON_REFERENCE`) wearing high-waisted espresso wool trousers and minimal gold studs wearing/styling Lustrous ivory silk-charmeuse wrap blouse (`@PRODUCT_REFERENCE`) with fluid bishop sleeves and tailored self-tie waist sash.

### D. Environment, Physical Geography & Prop Continuity
Minimalist sunlit white-plaster contemporary art gallery (`@LOCATION_REFERENCE`) with smooth poured concrete floor. Fixed spatial positions throughout.

### E. Cinematography
50mm gimbal tracking arc moving smoothly beside the curator, 24fps.

### F. Lighting
Soft diffused overhead gallery skylight (5300K) creating creamy liquid highlights on ivory silk.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Smooth 50mm side-tracking shot as `@PERSON_REFERENCE` walks steadily across the concrete gallery floor with billowing bishop sleeves catching light.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` pauses gently and adjusts the trailing silk waist sash cleanly.

### H. Audio
Soft silk charmeuse sleeve rustle, gentle heeled footsteps on gallery concrete, and vast quiet room tone. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid harsh plastic satin glare, garbled art paintings behind, extra sleeves, or distorted hands.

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
