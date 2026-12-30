# FC-080: The Ivory Bouclé Tweed Cropped Jacket Café

Category: Fashion and Clothing Advertisements
Subcategory: Classic Womenswear & French Chic
Concept ID: FC-080
Target Audience: Classic womenswear buyers aged 24–58
Recommended Platform: Instagram Reels / Pinterest (9:16)
Duration: 10 seconds
Difficulty: Beginner
Format: Reference-to-Video / Image-to-Video
Models:
- Happy Wan
- Seedance
- Kling

## Creative Idea

Sitting down at a sunlit sidewalk café table (`@LOCATION_REFERENCE`), `@PERSON_REFERENCE` fastens one antique-gold dome button on an ivory bouclé tweed jacket (`@PRODUCT_REFERENCE`) paired effortlessly with relaxed dark denim.

## Creative Objective

Show how classic French bouclé tweed elevates everyday dark denim.

## Why This Concept Works

Ivory bouclé tweed + relaxed dark denim is one of the highest-converting timeless womenswear pairings.

## Visual Hook

Morning sunlight catches intricate woven bouclé yarns and antique-gold dome buttons on a timeless ivory cropped jacket paired with denim.

## Required References

- `@PERSON_REFERENCE`: Woman (`@PERSON_REFERENCE`) wearing high-rise relaxed dark indigo jeans and pearl studs.
- `@PRODUCT_REFERENCE`: Structured ivory-and-ecru textured French bouclé tweed cropped collarless jacket (`@PRODUCT_REFERENCE`) with braided trim and antique gold dome buttons.
- `@LOCATION_REFERENCE`: Sunlit Parisian sidewalk café marble table (`@LOCATION_REFERENCE`) with crisp white espresso saucer.

## Expected Production Requirements

- 9:16 frame, 24fps natural cinema motion
- Generate reference sheets first from `prompts/character-sheets/` and `prompts/location/`
- Anchor Scene 2 with `@PREVIOUS_SCENE_LAST_FRAME` to preserve continuity

## Production Assets Summary

- **Characters Required:** 1 primary character (`@PERSON_REFERENCE` — Woman (`@PERSON_REFERENCE`) wearing high-rise relaxed dark indigo jeans and pearl studs)
- **Locations Required:** 1 primary location (`@LOCATION_REFERENCE` — Sunlit Parisian sidewalk café marble table (`@LOCATION_REFERENCE`) with crisp white espresso saucer)
- **Props / Products Required:** `@PRODUCT_REFERENCE` (Structured ivory-and-ecru textured French bouclé tweed cropped collarless jacket (`@PRODUCT_REFERENCE`) with braided trim and antique gold dome buttons)
- **Total Scenes Required:** 2 scene(s) (Scene 1: 0–5s, Scene 2: 5–10s)

## Prompt Files Directory

- **Character Sheet:** [character-sheet.md](prompts/character-sheets/character-sheet.md)
- **Location Sheet:** [location-sheet.md](prompts/location/location-sheet.md)
- **Scene-by-Scene Prompts:**
  - [Scene 1 Prompt (0–5s)](prompts/scenes/scene-01.md)
  - [Scene 2 Prompt (5–10s)](prompts/scenes/scene-02.md)

## Scene Breakdown

- **Scene 1 (0–5s):** 0–5s: Clean 50mm close-up framing the braided ivory bouclé texture and antique-gold dome buttons of `@PRODUCT_REFERENCE`.
- **Scene 2 (5–10s):** 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` buttons the middle gold button smoothly and rests her hand lightly near the porcelain saucer.

## Main Production Prompt

### A. Video Objective
Show how classic French bouclé tweed elevates everyday dark denim.

### B. Visual Style
Photorealistic 24fps editorial fashion aesthetic, 9:16 framing, natural textile texture, restrained color grading.

### C. Subject Description & Acting Task
Woman (`@PERSON_REFERENCE`) wearing high-rise relaxed dark indigo jeans and pearl studs wearing/styling Structured ivory-and-ecru textured French bouclé tweed cropped collarless jacket (`@PRODUCT_REFERENCE`) with braided trim and antique gold dome buttons.

### D. Environment, Physical Geography & Prop Continuity
Sunlit Parisian sidewalk café marble table (`@LOCATION_REFERENCE`) with crisp white espresso saucer. Fixed spatial positions throughout.

### E. Cinematography
50mm portrait prime at café table height, 24fps.

### F. Lighting
Warm crisp morning café sunlight (4900K) grazing textured bouclé loops and antique gold.

### G. Motion, Physics & Action Timing
- 0–5s: 0–5s: Clean 50mm close-up framing the braided ivory bouclé texture and antique-gold dome buttons of `@PRODUCT_REFERENCE`.
- 5–10s: 5–10s: Anchored to `@PREVIOUS_SCENE_LAST_FRAME`, `@PERSON_REFERENCE` buttons the middle gold button smoothly and rests her hand lightly near the porcelain saucer.

### H. Audio
Soft textured woven tweed brush, gentle porcelain saucer clink, and quiet morning street murmur. No music.

### I. Ending
Final frame holds clean editorial silhouette with unobstructed margins.

### J. Negative Instructions & Continuity Lock
Avoid flat printed tweed pattern, garbled luxury brand logos, extra buttons, or distorted fingers.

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
